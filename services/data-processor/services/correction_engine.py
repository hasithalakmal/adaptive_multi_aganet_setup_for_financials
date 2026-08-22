"""
Handles re-uploaded corrected quarantine file processing.
For each row in the corrected CSV:
  - discard=true  → mark raw DISCARD, quarantine DISCARD
  - bypass=true   → insert clean directly, quarantine ACCEPTED
  - both false    → re-validate; if pass → FIXED+clean; if fail → NOT_FIXED+new quarantine
"""
import io
import pandas as pd
import httpx
from sqlalchemy.orm import Session
from sqlalchemy import text

from config import settings
from models import SupplierBatch, Supplier, SupplierRuleAssociation, SupplierRuleParam
from schemas import CorrectionResult


def _get_rules(supplier_id: int, country: str, db: Session):
    return (
        db.query(SupplierRuleAssociation)
        .filter(
            SupplierRuleAssociation.supplier_id == supplier_id,
            SupplierRuleAssociation.country == country,
            SupplierRuleAssociation.is_active == 1,
        )
        .order_by(SupplierRuleAssociation.index_number)
        .all()
    )


def _get_params(assoc_id: int, db: Session):
    return (
        db.query(SupplierRuleParam)
        .filter(SupplierRuleParam.rule_association_id == assoc_id)
        .order_by(SupplierRuleParam.index_number)
        .all()
    )


def process_correction(supplier_batch_id: int, version_id: int, db: Session) -> CorrectionResult:
    batch = db.query(SupplierBatch).filter(SupplierBatch.id == supplier_batch_id).first()
    if not batch:
        raise ValueError("Supplier batch not found")

    supplier = db.query(Supplier).filter(Supplier.id == batch.supplier_id).first()
    supplier_name = supplier.supplier_code
    country = batch.country

    # Download corrected CSV from File Manager via HTTP (not local path — different container)
    with httpx.Client(timeout=60) as client:
        resp = client.get(f"{settings.FILE_MANAGER_URL}/api/v1/download/converted/{supplier_batch_id}/{version_id}")
        resp.raise_for_status()

    df = pd.read_csv(io.BytesIO(resp.content), dtype=str).fillna("")

    raw_table = f"{supplier_name}_raw_data"
    clean_table = f"{supplier_name}_clean_data"
    quarantine_table = f"{supplier_name}_quarantine_data"
    error_table = f"{supplier_name}_error_data"

    # Detect data columns (exclude control/meta columns)
    meta_cols = {"id", "raw_data_refferance", "supplier_batch_id", "version_id", "status",
                 "clean_data_refferance", "new_quarantine_refferance", "discard", "bypass"}
    error_col_prefix = "error_"
    data_cols = [c for c in df.columns if c not in meta_cols and not c.startswith(error_col_prefix)]

    rules = _get_rules(supplier.id, country, db)

    discarded = bypassed = newly_cleaned = still_quarantine = 0

    for _, row in df.iterrows():
        quarantine_id = int(row.get("id", 0)) if row.get("id") else None
        raw_ref = int(row.get("raw_data_refferance", 0)) if row.get("raw_data_refferance") else None
        discard = str(row.get("discard", "false")).strip().lower() in ("true", "1", "yes")
        bypass = str(row.get("bypass", "false")).strip().lower() in ("true", "1", "yes")

        row_data = {c: row[c] if row[c] != "" else None for c in data_cols if c in row}

        with db.get_bind().connect() as conn:
            if discard:
                if raw_ref:
                    conn.execute(text(f"UPDATE `{raw_table}` SET status='DISCARD' WHERE id=:id"), {"id": raw_ref})
                if quarantine_id:
                    conn.execute(text(f"UPDATE `{quarantine_table}` SET status='DISCARD' WHERE id=:id"), {"id": quarantine_id})
                conn.commit()
                discarded += 1
                continue

            if bypass:
                # Insert directly to clean_data
                col_names = ", ".join(f"`{c}`" for c in data_cols if c in row_data)
                placeholders = ", ".join(f":{c}" for c in data_cols if c in row_data)
                p = {c: row_data[c] for c in data_cols if c in row_data}
                p.update({"supplier_batch_id": supplier_batch_id, "version_id": version_id, "raw_data_refferance": raw_ref or 0})
                result = conn.execute(
                    text(f"INSERT INTO `{clean_table}` (supplier_batch_id, version_id, raw_data_refferance, {col_names}, status) VALUES (:supplier_batch_id, :version_id, :raw_data_refferance, {placeholders}, 'READY')"),
                    p,
                )
                new_clean_id = result.lastrowid
                if raw_ref:
                    conn.execute(text(f"UPDATE `{raw_table}` SET status='CLEANED' WHERE id=:id"), {"id": raw_ref})
                if quarantine_id:
                    conn.execute(
                        text(f"UPDATE `{quarantine_table}` SET status='ACCEPTED', clean_data_refferance=:cid WHERE id=:id"),
                        {"cid": new_clean_id, "id": quarantine_id},
                    )
                conn.commit()
                bypassed += 1
                continue

        # Re-validate
        transformed_data = dict(row_data)
        validation_errors: list[dict] = []

        for rule in rules:
            params = _get_params(rule.id, db)
            input_params = [p for p in params if p.type == "INPUT"]
            output_params = [p for p in params if p.type == "OUTPUT"]
            inputs = {p.field_name: transformed_data.get(p.field_name) for p in input_params}

            if rule.type == "TRANSFORM":
                try:
                    with httpx.Client(timeout=30) as client:
                        resp = client.post(
                            f"{settings.TRANSFORMATION_SERVICE_URL}/api/v1/execute",
                            json={"transformation_key": rule.key_name, "inputs": inputs},
                        )
                        resp.raise_for_status()
                        result = resp.json()
                    for out_param in output_params:
                        if out_param.field_name in result.get("outputs", {}):
                            transformed_data[out_param.field_name] = result["outputs"][out_param.field_name]
                except Exception:
                    pass

            elif rule.type == "VALIDATE":
                try:
                    with httpx.Client(timeout=30) as client:
                        resp = client.post(
                            f"{settings.VALIDATION_SERVICE_URL}/api/v1/execute",
                            json={"rule_key": rule.key_name, "inputs": inputs},
                        )
                        resp.raise_for_status()
                        result = resp.json()
                    if not result.get("valid", True):
                        for p in input_params:
                            validation_errors.append({"field_name": p.field_name, "error_note": result.get("description", "")})
                except Exception as e:
                    for p in input_params:
                        validation_errors.append({"field_name": p.field_name, "error_note": f"Service error: {e}"})

        with db.get_bind().connect() as conn:
            if not validation_errors:
                col_names = ", ".join(f"`{c}`" for c in transformed_data)
                placeholders = ", ".join(f":{c}" for c in transformed_data)
                p = dict(transformed_data)
                p.update({"supplier_batch_id": supplier_batch_id, "version_id": version_id, "raw_data_refferance": raw_ref or 0})
                result = conn.execute(
                    text(f"INSERT INTO `{clean_table}` (supplier_batch_id, version_id, raw_data_refferance, {col_names}, status) VALUES (:supplier_batch_id, :version_id, :raw_data_refferance, {placeholders}, 'READY')"),
                    p,
                )
                new_clean_id = result.lastrowid
                if raw_ref:
                    conn.execute(text(f"UPDATE `{raw_table}` SET status='CLEANED' WHERE id=:id"), {"id": raw_ref})
                if quarantine_id:
                    conn.execute(
                        text(f"UPDATE `{quarantine_table}` SET status='FIXED', clean_data_refferance=:cid WHERE id=:id"),
                        {"cid": new_clean_id, "id": quarantine_id},
                    )
                conn.commit()
                newly_cleaned += 1
            else:
                col_names = ", ".join(f"`{c}`" for c in transformed_data)
                placeholders = ", ".join(f":{c}" for c in transformed_data)
                p = dict(transformed_data)
                p.update({"supplier_batch_id": supplier_batch_id, "version_id": version_id, "raw_data_refferance": raw_ref or 0})
                result = conn.execute(
                    text(f"INSERT INTO `{quarantine_table}` (supplier_batch_id, version_id, raw_data_refferance, {col_names}, status) VALUES (:supplier_batch_id, :version_id, :raw_data_refferance, {placeholders}, 'PENDING')"),
                    p,
                )
                new_q_id = result.lastrowid
                for err in validation_errors:
                    conn.execute(
                        text(f"INSERT INTO `{error_table}` (quarantine_record_id, field_name, error_note) VALUES (:qid, :field, :note)"),
                        {"qid": new_q_id, "field": err["field_name"], "note": err["error_note"]},
                    )
                if quarantine_id:
                    conn.execute(
                        text(f"UPDATE `{quarantine_table}` SET status='NOT_FIXED', new_quarantine_refferance=:nqid WHERE id=:id"),
                        {"nqid": new_q_id, "id": quarantine_id},
                    )
                conn.commit()
                still_quarantine += 1

    total = discarded + bypassed + newly_cleaned + still_quarantine
    return CorrectionResult(
        supplier_batch_id=supplier_batch_id,
        version_id=version_id,
        total_processed=total,
        discarded=discarded,
        bypassed=bypassed,
        newly_cleaned=newly_cleaned,
        still_quarantine=still_quarantine,
    )
