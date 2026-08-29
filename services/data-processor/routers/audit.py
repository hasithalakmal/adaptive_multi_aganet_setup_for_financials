from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List, Optional, Any, Dict

from database import get_db

router = APIRouter()


@router.get("/audit/summary", tags=["audit"])
def get_audit_summary(
    supplier_batch_id: int = Query(...),
    version_id: int = Query(...),
    db: Session = Depends(get_db),
):
    """Return all audit steps for a given batch + version, ordered by started_at."""
    with db.get_bind().connect() as conn:
        rows = conn.execute(
            text(
                "SELECT id, supplier_batch_id, version_id, profile_name, step_name, step_status, "
                "records_in, records_out, records_failed, started_at, completed_at, duration_ms, error_message "
                "FROM batch_execution_audit "
                "WHERE supplier_batch_id = :sbid AND version_id = :vid "
                "ORDER BY started_at ASC"
            ),
            {"sbid": supplier_batch_id, "vid": version_id},
        )
        steps = [dict(r._mapping) for r in rows]

    return {"supplier_batch_id": supplier_batch_id, "version_id": version_id, "steps": steps}


@router.get("/audit/profile", tags=["audit"])
def get_audit_profile(
    profile_name: str = Query(...),
    db: Session = Depends(get_db),
):
    """Return per-batch timing summary across all batches in a profile."""
    with db.get_bind().connect() as conn:
        rows = conn.execute(
            text(
                "SELECT supplier_batch_id, version_id, profile_name, step_name, step_status, "
                "records_in, records_out, records_failed, duration_ms "
                "FROM batch_execution_audit "
                "WHERE profile_name = :profile "
                "ORDER BY supplier_batch_id ASC, version_id ASC, started_at ASC"
            ),
            {"profile": profile_name},
        )
        all_rows = [dict(r._mapping) for r in rows]

    # Group by (supplier_batch_id, version_id)
    grouped: Dict[tuple, Dict[str, Any]] = {}
    for r in all_rows:
        key = (r["supplier_batch_id"], r["version_id"])
        if key not in grouped:
            grouped[key] = {
                "supplier_batch_id": r["supplier_batch_id"],
                "version_id": r["version_id"],
                "profile_name": r["profile_name"],
                "steps": [],
                "total_duration_ms": 0,
            }
        step_entry = {
            "step_name": r["step_name"],
            "step_status": r["step_status"],
            "duration_ms": r["duration_ms"],
            "records_in": r["records_in"],
            "records_out": r["records_out"],
            "records_failed": r["records_failed"],
        }
        grouped[key]["steps"].append(step_entry)
        if r["duration_ms"] is not None:
            grouped[key]["total_duration_ms"] += r["duration_ms"]

    return list(grouped.values())
