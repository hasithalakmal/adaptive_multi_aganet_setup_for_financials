from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
import httpx

from config import settings
from database import get_db
from models import SupplierBatch, Supplier
from schemas import PublishResult

router = APIRouter()


@router.put("/publish/{supplier_batch_id}", response_model=PublishResult, tags=["publish"])
def publish_batch(supplier_batch_id: int, db: Session = Depends(get_db)):
    batch = db.query(SupplierBatch).filter(SupplierBatch.id == supplier_batch_id).first()
    if not batch:
        raise HTTPException(status_code=404, detail="Supplier batch not found")

    supplier = db.query(Supplier).filter(Supplier.id == batch.supplier_id).first()
    supplier_name = supplier.supplier_code
    clean_table = f"{supplier_name}_clean_data"

    # Fetch all READY clean records for the batch
    with db.get_bind().connect() as conn:
        rows = conn.execute(
            text(f"SELECT * FROM `{clean_table}` WHERE supplier_batch_id = :sbid AND status = 'READY'"),
            {"sbid": supplier_batch_id},
        )
        records = [dict(r._mapping) for r in rows]

        count = len(records)
        if count == 0:
            return PublishResult(supplier_batch_id=supplier_batch_id, records_published=0, status="NO_RECORDS")

        # Forward to Financial API
        try:
            with httpx.Client(timeout=60) as client:
                resp = client.post(
                    f"{settings.FINANCIAL_API_URL}/api/v1/publish",
                    json={
                        "supplier_batch_id": supplier_batch_id,
                        "supplier_name": supplier_name,
                        "records": records,
                    },
                )
                resp.raise_for_status()
        except Exception as e:
            raise HTTPException(status_code=502, detail=f"Financial API error: {e}")

        # Mark records as PUBLISHED
        conn.execute(
            text(f"UPDATE `{clean_table}` SET status='PUBLISHED' WHERE supplier_batch_id = :sbid AND status = 'READY'"),
            {"sbid": supplier_batch_id},
        )
        conn.commit()

    return PublishResult(supplier_batch_id=supplier_batch_id, records_published=count, status="PUBLISHED")
