from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from sqlalchemy import text
import httpx

from config import settings
from database import get_db
from models import SupplierBatch, Supplier
from schemas import PublishRequest, PublishResult

router = APIRouter()

_BATCH_SIZE = 500


def _safe_float(value, multiplier):
    """Try to convert value to float and apply multiplier; return None for non-numeric values."""
    try:
        return float(value) * float(multiplier)
    except (TypeError, ValueError):
        return None


def _load_field_mapping(supplier_code: str, engine):
    """Return list of mapping dicts for the given supplier_code."""
    with engine.connect() as conn:
        rows = conn.execute(
            text(
                "SELECT supplier_field, gold_zone_table, gold_zone_field, data_type, unit_multiplier "
                "FROM supplier_field_mapping WHERE supplier_code = :sc"
            ),
            {"sc": supplier_code},
        )
        return [dict(r._mapping) for r in rows]


def _apply_mapping(record: dict, mapping: list) -> dict:
    """Build a flat gold-zone dict from a clean record using the field mapping."""
    if not mapping:
        # No mapping configured — pass through as-is (FA handles missing fields gracefully)
        return dict(record)

    normalized = {}
    for m in mapping:
        supplier_field = m["supplier_field"]
        gold_field = m["gold_zone_field"]
        data_type = (m.get("data_type") or "VARCHAR").upper()
        multiplier = m.get("unit_multiplier") or 1

        raw_val = record.get(supplier_field)
        if raw_val is None or raw_val == "":
            continue

        if data_type in ("DECIMAL", "INT", "INTEGER", "FLOAT", "BIGINT", "NUMERIC", "DOUBLE"):
            normalized[gold_field] = _safe_float(raw_val, multiplier)
        else:
            normalized[gold_field] = raw_val

    return normalized


@router.put("/publish/{supplier_batch_id}", response_model=PublishResult, tags=["publish"])
def publish_batch(
    supplier_batch_id: int,
    body: PublishRequest = Body(default=None),
    db: Session = Depends(get_db),
):
    profile_name = body.profile_name if body else "default"

    batch = db.query(SupplierBatch).filter(SupplierBatch.id == supplier_batch_id).first()
    if not batch:
        raise HTTPException(status_code=404, detail="Supplier batch not found")

    supplier = db.query(Supplier).filter(Supplier.id == batch.supplier_id).first()
    supplier_name = supplier.supplier_code
    clean_table = f"{supplier_name}_clean_data"
    engine = db.get_bind()

    # Fetch all READY clean records for the batch
    with engine.connect() as conn:
        rows = conn.execute(
            text(f"SELECT * FROM `{clean_table}` WHERE supplier_batch_id = :sbid AND status = 'READY'"),
            {"sbid": supplier_batch_id},
        )
        records = [dict(r._mapping) for r in rows]

    count = len(records)
    if count == 0:
        return PublishResult(supplier_batch_id=supplier_batch_id, records_published=0, status="NO_RECORDS")

    # Load field mapping for this supplier
    mapping = _load_field_mapping(supplier_name, engine)

    # Build normalized records
    normalized_records = [_apply_mapping(rec, mapping) for rec in records]

    # Send to Financial API in batches of 500
    try:
        with httpx.Client(timeout=60) as client:
            for i in range(0, len(normalized_records), _BATCH_SIZE):
                batch_slice = normalized_records[i: i + _BATCH_SIZE]
                resp = client.post(
                    f"{settings.FINANCIAL_API_URL}/api/v1/publish",
                    json={
                        "supplier_batch_id": supplier_batch_id,
                        "supplier_code": supplier_name,
                        "profile_name": profile_name,
                        "records": batch_slice,
                    },
                )
                resp.raise_for_status()
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Financial API error: {e}")

    # Mark records as PUBLISHED
    with engine.connect() as conn:
        conn.execute(
            text(f"UPDATE `{clean_table}` SET status='PUBLISHED' WHERE supplier_batch_id = :sbid AND status = 'READY'"),
            {"sbid": supplier_batch_id},
        )
        conn.commit()

    return PublishResult(supplier_batch_id=supplier_batch_id, records_published=count, status="PUBLISHED")
