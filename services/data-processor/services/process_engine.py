"""
Core data processing orchestration:
1. Fetch CSV from File Manager
2. Create supplier tables if missing
3. Insert rows to raw_data (READY)
4. Load supplier rules
5. Per row: apply transformations → apply validations → route to clean/quarantine
6. Call File Manager to store output files
"""
import pandas as pd
import httpx
from sqlalchemy.orm import Session
from sqlalchemy import text

from config import settings
from models import SupplierBatch, Supplier, SupplierRuleAssociation, SupplierRuleParam
from services.table_factory import create_supplier_tables
from schemas import ProcessResult, ErrorBreakdownItem


def _get_supplier_name(batch_id: int, db: Session) -> str:
    batch = db.query(SupplierBatch).filter(SupplierBatch.id == batch_id).first()
    supplier = db.query(Supplier).filter(Supplier.id == batch.supplier_id).first()
    return supplier.supplier_code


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


def process_batch(supplier_batch_id: int, version_id: int, db: Session) -> ProcessResult:
    batch = db.query(SupplierBatch).filter(SupplierBatch.id == supplier_batch_id).first()
    if not batch:
        raise ValueError("Supplier batch not found")

    supplier = db.query(Supplier).filter(Supplier.id == batch.supplier_id).first()
    supplier_name = supplier.supplier_code
    country = batch.country

    # 1. Get CSV path from File Manager
    with httpx.Client(timeout=30) as client:
        resp = client.get(f"{settings.FILE_MANAGER_URL}/api/v1/supplier-batch-inputs/{supplier_batch_id}/{version_id}")
        resp.raise_for_status()
        input_record = resp.json()

    csv_path = input_record["output_file_path"]
    df = pd.read_csv(csv_path, dtype=str).fillna("")

    # 2. Create tables if missing
    create_supplier_tables(supplier_name, df, db.get_bind())

    # 3. Insert all rows to raw_data with READY status
    raw_table = f"{supplier_name}_raw_data"
    data_cols = list(df.columns)
    raw_ids = []

    with db.get_bind().connect() as conn:
        for _, row in df.iterrows():
            col_names = ", ".join(f"`{c}`" for c in data_cols)
            placeholders = ", ".join(f":{c}" for c in data_cols)
            params = {c: (row[c] if row[c] != "" else None) for c in data_cols}
            params["supplier_batch_id"] = supplier_batch_id
            params["version_id"] = version_id
            result = conn.execute(
                text(f"INSERT INTO `{raw_table}` (supplier_batch_id, version_id, {col_names}, status) VALUES (:supplier_batch_id, :version_id, {placeholders}, 'READY')"),
                params,
            )
            raw_ids.append(result.lastrowid)
        conn.commit()

    # 4. Load supplier rules
    rules = _get_rules(supplier.id, country, db)

    # 5. Process each row
    clean_table = f"{supplier_name}_clean_data"
    quarantine_table = f"{supplier_name}_quarantine_data"
    error_table = f"{supplier_name}_error_data"

    clean_records = []
    quarantine_records = []
    error_breakdown: dict[str, int] = {}

    for idx, (_, row) in enumerate(df.iterrows()):
        raw_id = raw_ids[idx]
        row_data = {c: row[c] if row[c] != "" else None for c in data_cols}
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
                    pass  # Transformation failure is non-fatal; continue with original value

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
                            error_breakdown[p.field_name] = error_breakdown.get(p.field_name, 0) + 1
                except Exception as e:
                    for p in input_params:
                        validation_errors.append({"field_name": p.field_name, "error_note": f"Service error: {e}"})

        if not validation_errors:
            # Write to clean_data
            with db.get_bind().connect() as conn:
                col_names = ", ".join(f"`{c}`" for c in data_cols)
                placeholders = ", ".join(f":{c}" for c in data_cols)
                p = {c: transformed_data.get(c) for c in data_cols}
                p.update({"supplier_batch_id": supplier_batch_id, "version_id": version_id, "raw_data_refferance": raw_id})
                conn.execute(
                    text(f"INSERT INTO `{clean_table}` (supplier_batch_id, version_id, raw_data_refferance, {col_names}, status) VALUES (:supplier_batch_id, :version_id, :raw_data_refferance, {placeholders}, 'READY')"),
                    p,
                )
                conn.execute(text(f"UPDATE `{raw_table}` SET status='CLEANED' WHERE id=:id"), {"id": raw_id})
                conn.commit()
            clean_records.append(transformed_data)
        else:
            # Write to quarantine_data + error_data
            with db.get_bind().connect() as conn:
                col_names = ", ".join(f"`{c}`" for c in data_cols)
                placeholders = ", ".join(f":{c}" for c in data_cols)
                p = {c: transformed_data.get(c) for c in data_cols}
                p.update({"supplier_batch_id": supplier_batch_id, "version_id": version_id, "raw_data_refferance": raw_id})
                result = conn.execute(
                    text(f"INSERT INTO `{quarantine_table}` (supplier_batch_id, version_id, raw_data_refferance, {col_names}, status) VALUES (:supplier_batch_id, :version_id, :raw_data_refferance, {placeholders}, 'PENDING')"),
                    p,
                )
                quarantine_id = result.lastrowid
                for err in validation_errors:
                    conn.execute(
                        text(f"INSERT INTO `{error_table}` (quarantine_record_id, field_name, error_note) VALUES (:qid, :field, :note)"),
                        {"qid": quarantine_id, "field": err["field_name"], "note": err["error_note"]},
                    )
                conn.execute(text(f"UPDATE `{raw_table}` SET status='QUARANTINE' WHERE id=:id"), {"id": raw_id})
                conn.commit()

            # Build quarantine record with error columns
            q_record = dict(transformed_data)
            q_record["id"] = quarantine_id
            q_record["raw_data_refferance"] = raw_id
            for err in validation_errors:
                q_record[f"error_{err['field_name']}"] = err["error_note"]
            quarantine_records.append(q_record)

    # 6. Call File Manager to store output files
    total = len(raw_ids)
    cleaned = len(clean_records)
    quarantined = len(quarantine_records)

    try:
        with httpx.Client(timeout=60) as client:
            client.post(
                f"{settings.FILE_MANAGER_URL}/api/v1/store-output",
                json={
                    "supplier_batch_id": supplier_batch_id,
                    "version_id": version_id,
                    "clean_records": clean_records,
                    "quarantine_records": quarantine_records,
                },
            )
    except Exception:
        pass  # Output file storage failure doesn't fail the process

    breakdown = [
        ErrorBreakdownItem(
            field_name=field,
            error_count=count,
            percentage=round(count / total * 100, 2) if total > 0 else 0,
        )
        for field, count in error_breakdown.items()
    ]

    return ProcessResult(
        supplier_batch_id=supplier_batch_id,
        version_id=version_id,
        total_records=total,
        cleaned_count=cleaned,
        quarantine_count=quarantined,
        cleaned_percentage=round(cleaned / total * 100, 2) if total > 0 else 0,
        quarantine_percentage=round(quarantined / total * 100, 2) if total > 0 else 0,
        error_breakdown=breakdown,
    )
