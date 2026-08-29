"""
Core data processing orchestration:
1. Fetch CSV from File Manager
2. Create supplier tables if missing
3. Insert rows to raw_data (READY)
4. Load supplier rules
5. Per row: apply transformations → apply validations → route to clean/quarantine
6. Call File Manager to store output files
"""
import io
from datetime import datetime, timezone
import pandas as pd
import httpx
from sqlalchemy.orm import Session
from sqlalchemy import text

from config import settings
from models import SupplierBatch, Supplier, SupplierRuleAssociation, SupplierRuleParam
from services.table_factory import create_supplier_tables
from schemas import ProcessResult, ErrorBreakdownItem


def _log_step(engine, supplier_batch_id: int, version_id: int, profile_name: str,
              step_name: str, status: str, records_in=None, records_out=None,
              records_failed=None, started_at=None, completed_at=None, error_msg=None):
    duration_ms = None
    if started_at and completed_at:
        duration_ms = int((completed_at - started_at).total_seconds() * 1000)
    with engine.connect() as conn:
        conn.execute(text("""
            INSERT INTO batch_execution_audit
            (supplier_batch_id, version_id, profile_name, step_name, step_status,
             records_in, records_out, records_failed, started_at, completed_at, duration_ms, error_message)
            VALUES (:sbid, :vid, :profile, :step, :status, :rin, :rout, :rfail, :start, :end, :dur, :err)
        """), {
            "sbid": supplier_batch_id, "vid": version_id, "profile": profile_name,
            "step": step_name, "status": status, "rin": records_in, "rout": records_out,
            "rfail": records_failed, "start": started_at, "end": completed_at,
            "dur": duration_ms, "err": error_msg
        })
        conn.commit()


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


def process_batch(supplier_batch_id: int, version_id: int, db: Session, profile_name: str = None, fm_batch_id: int = None) -> ProcessResult:
    batch = db.query(SupplierBatch).filter(SupplierBatch.id == supplier_batch_id).first()
    if not batch:
        raise ValueError("Supplier batch not found")

    supplier = db.query(Supplier).filter(Supplier.id == batch.supplier_id).first()
    supplier_name = supplier.supplier_code
    country = batch.country
    engine = db.get_bind()

    # 1. Download converted CSV from File Manager via HTTP (not local path — different container)
    # Use fm_batch_id if provided (when FM and DP have different batch ID sequences)
    download_batch_id = fm_batch_id if fm_batch_id is not None else supplier_batch_id
    step_start = datetime.now(timezone.utc)
    _log_step(engine, supplier_batch_id, version_id, profile_name, "CSV_DOWNLOAD", "STARTED", started_at=step_start)
    try:
        with httpx.Client(timeout=60) as client:
            resp = client.get(f"{settings.FILE_MANAGER_URL}/api/v1/download/converted/{download_batch_id}/{version_id}")
            resp.raise_for_status()
        df = pd.read_csv(io.BytesIO(resp.content), dtype=str).fillna("")
        step_end = datetime.now(timezone.utc)
        _log_step(engine, supplier_batch_id, version_id, profile_name, "CSV_DOWNLOAD", "COMPLETED",
                  records_out=len(df), started_at=step_start, completed_at=step_end)
    except Exception as e:
        step_end = datetime.now(timezone.utc)
        _log_step(engine, supplier_batch_id, version_id, profile_name, "CSV_DOWNLOAD", "FAILED",
                  started_at=step_start, completed_at=step_end, error_msg=str(e))
        raise

    # 2. Create tables if missing
    step_start = datetime.now(timezone.utc)
    _log_step(engine, supplier_batch_id, version_id, profile_name, "TABLE_CREATE", "STARTED", started_at=step_start)
    try:
        create_supplier_tables(supplier_name, df, engine)
        step_end = datetime.now(timezone.utc)
        _log_step(engine, supplier_batch_id, version_id, profile_name, "TABLE_CREATE", "COMPLETED",
                  started_at=step_start, completed_at=step_end)
    except Exception as e:
        step_end = datetime.now(timezone.utc)
        _log_step(engine, supplier_batch_id, version_id, profile_name, "TABLE_CREATE", "FAILED",
                  started_at=step_start, completed_at=step_end, error_msg=str(e))
        raise

    # 3. Insert all rows to raw_data with READY status
    raw_table = f"{supplier_name}_raw_data"
    data_cols = list(df.columns)
    raw_ids = []

    step_start = datetime.now(timezone.utc)
    _log_step(engine, supplier_batch_id, version_id, profile_name, "RAW_INSERT", "STARTED",
              records_in=len(df), started_at=step_start)
    try:
        with engine.connect() as conn:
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
        step_end = datetime.now(timezone.utc)
        _log_step(engine, supplier_batch_id, version_id, profile_name, "RAW_INSERT", "COMPLETED",
                  records_in=len(df), records_out=len(raw_ids), started_at=step_start, completed_at=step_end)
    except Exception as e:
        step_end = datetime.now(timezone.utc)
        _log_step(engine, supplier_batch_id, version_id, profile_name, "RAW_INSERT", "FAILED",
                  records_in=len(df), started_at=step_start, completed_at=step_end, error_msg=str(e))
        raise

    # 4. Load supplier rules
    rules = _get_rules(supplier.id, country, db)

    # 5. Process each row
    clean_table = f"{supplier_name}_clean_data"
    quarantine_table = f"{supplier_name}_quarantine_data"
    error_table = f"{supplier_name}_error_data"

    clean_records = []
    quarantine_records = []
    error_breakdown: dict[str, int] = {}

    # Pre-load all rule params to avoid per-row DB queries
    rule_params_cache = {rule.id: _get_params(rule.id, db) for rule in rules}

    # Accumulators for batched DB writes
    clean_rows_pending = []       # (raw_id, transformed_data)
    quarantine_rows_pending = []  # (raw_id, transformed_data, [errors])

    col_names_sql = ", ".join(f"`{c}`" for c in data_cols)
    placeholders_sql = ", ".join(f":{c}" for c in data_cols)

    step_start = datetime.now(timezone.utc)
    _log_step(engine, supplier_batch_id, version_id, profile_name, "VALIDATE_TRANSFORM", "STARTED",
              records_in=len(raw_ids), started_at=step_start)
    try:
        # Single shared HTTP client for the entire batch — eliminates per-call TCP handshake overhead
        with httpx.Client(timeout=30) as http:
            for idx, (_, row) in enumerate(df.iterrows()):
                raw_id = raw_ids[idx]
                row_data = {c: row[c] if row[c] != "" else None for c in data_cols}
                transformed_data = dict(row_data)
                validation_errors: list[dict] = []

                for rule in rules:
                    params = rule_params_cache[rule.id]
                    input_params = [p for p in params if p.type == "INPUT"]
                    output_params = [p for p in params if p.type == "OUTPUT"]

                    inputs = {p.field_name: transformed_data.get(p.field_name) for p in input_params}

                    if rule.type == "TRANSFORM":
                        try:
                            resp = http.post(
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
                            resp = http.post(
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
                    clean_rows_pending.append((raw_id, transformed_data))
                    clean_records.append(transformed_data)
                else:
                    quarantine_rows_pending.append((raw_id, transformed_data, validation_errors))

        # Batch-write clean rows
        if clean_rows_pending:
            with engine.connect() as conn:
                for raw_id, tdata in clean_rows_pending:
                    p = {c: tdata.get(c) for c in data_cols}
                    p.update({"supplier_batch_id": supplier_batch_id, "version_id": version_id, "raw_data_refferance": raw_id})
                    conn.execute(
                        text(f"INSERT INTO `{clean_table}` (supplier_batch_id, version_id, raw_data_refferance, {col_names_sql}, status) VALUES (:supplier_batch_id, :version_id, :raw_data_refferance, {placeholders_sql}, 'READY')"),
                        p,
                    )
                clean_ids = [r for r, _ in clean_rows_pending]
                if clean_ids:
                    id_list = ", ".join(str(i) for i in clean_ids)
                    conn.execute(text(f"UPDATE `{raw_table}` SET status='CLEANED' WHERE id IN ({id_list})"))
                conn.commit()

        # Batch-write quarantine rows
        if quarantine_rows_pending:
            with engine.connect() as conn:
                for raw_id, tdata, errors in quarantine_rows_pending:
                    p = {c: tdata.get(c) for c in data_cols}
                    p.update({"supplier_batch_id": supplier_batch_id, "version_id": version_id, "raw_data_refferance": raw_id})
                    result = conn.execute(
                        text(f"INSERT INTO `{quarantine_table}` (supplier_batch_id, version_id, raw_data_refferance, {col_names_sql}, status) VALUES (:supplier_batch_id, :version_id, :raw_data_refferance, {placeholders_sql}, 'PENDING')"),
                        p,
                    )
                    quarantine_id = result.lastrowid
                    for err in errors:
                        conn.execute(
                            text(f"INSERT INTO `{error_table}` (quarantine_record_id, field_name, error_note) VALUES (:qid, :field, :note)"),
                            {"qid": quarantine_id, "field": err["field_name"], "note": err["error_note"]},
                        )
                    q_record = dict(tdata)
                    q_record["id"] = quarantine_id
                    q_record["raw_data_refferance"] = raw_id
                    for err in errors:
                        q_record[f"error_{err['field_name']}"] = err["error_note"]
                    quarantine_records.append(q_record)
                quar_ids = [r for r, _, _ in quarantine_rows_pending]
                if quar_ids:
                    id_list = ", ".join(str(i) for i in quar_ids)
                    conn.execute(text(f"UPDATE `{raw_table}` SET status='QUARANTINE' WHERE id IN ({id_list})"))
                conn.commit()

        step_end = datetime.now(timezone.utc)
        _log_step(engine, supplier_batch_id, version_id, profile_name, "VALIDATE_TRANSFORM", "COMPLETED",
                  records_in=len(raw_ids), records_out=len(clean_records), records_failed=len(quarantine_records),
                  started_at=step_start, completed_at=step_end)
    except Exception as e:
        step_end = datetime.now(timezone.utc)
        _log_step(engine, supplier_batch_id, version_id, profile_name, "VALIDATE_TRANSFORM", "FAILED",
                  records_in=len(raw_ids), started_at=step_start, completed_at=step_end, error_msg=str(e))
        raise

    # 6. Call File Manager to store output files
    total = len(raw_ids)
    cleaned = len(clean_records)
    quarantined = len(quarantine_records)

    step_start = datetime.now(timezone.utc)
    _log_step(engine, supplier_batch_id, version_id, profile_name, "OUTPUT_STORE", "STARTED", started_at=step_start)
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
        step_end = datetime.now(timezone.utc)
        _log_step(engine, supplier_batch_id, version_id, profile_name, "OUTPUT_STORE", "COMPLETED",
                  started_at=step_start, completed_at=step_end)
    except Exception as e:
        step_end = datetime.now(timezone.utc)
        _log_step(engine, supplier_batch_id, version_id, profile_name, "OUTPUT_STORE", "FAILED",
                  started_at=step_start, completed_at=step_end, error_msg=str(e))
        # Output file storage failure doesn't fail the process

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
