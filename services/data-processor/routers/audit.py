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
    """Return per-batch timing summary across all batches in a profile.

    Returns only COMPLETED/FAILED steps (not STARTED) so the frontend
    can accurately determine batch status.  Enriches each row with
    supplier_code and batch_year from the supplier_batch / suppliers tables.
    """
    with db.get_bind().connect() as conn:
        rows = conn.execute(
            text(
                "SELECT bea.supplier_batch_id AS batch_int_id, bea.version_id, bea.profile_name, "
                "bea.step_name, bea.step_status, "
                "bea.records_in, bea.records_out, bea.records_failed, bea.duration_ms, "
                "s.supplier_code, sb.supplier_batch_id AS batch_name "
                "FROM batch_execution_audit bea "
                "INNER JOIN ("
                "  SELECT MAX(id) AS max_id FROM batch_execution_audit "
                "  WHERE profile_name = :profile AND step_status IN ('COMPLETED', 'FAILED') "
                "  GROUP BY supplier_batch_id, version_id, step_name"
                ") latest ON bea.id = latest.max_id "
                "LEFT JOIN supplier_batch sb ON sb.id = bea.supplier_batch_id "
                "LEFT JOIN suppliers s ON s.id = sb.supplier_id "
                "ORDER BY bea.supplier_batch_id ASC, bea.version_id ASC, bea.step_name ASC"
            ),
            {"profile": profile_name},
        )
        all_rows = [dict(r._mapping) for r in rows]

    # Extract batch year from batch_name (e.g. "quantfeed_2021_data" → 2021)
    def _parse_year(name: Optional[str]) -> Optional[int]:
        if not name:
            return None
        for part in (name or "").split("_"):
            if part.isdigit() and len(part) == 4:
                return int(part)
        return None

    # Group by (batch_int_id, version_id)
    grouped: Dict[tuple, Dict[str, Any]] = {}
    for r in all_rows:
        key = (r["batch_int_id"], r["version_id"])
        if key not in grouped:
            grouped[key] = {
                "supplier_batch_id": r["batch_int_id"],
                "version_id": r["version_id"],
                "profile_name": r["profile_name"],
                "supplier_code": r.get("supplier_code"),
                "batch_year": _parse_year(r.get("batch_name")),
                "steps": [],
                "total_duration_ms": 0,
            }
        step_entry = {
            "step_name": r["step_name"].lower(),
            "step_status": r["step_status"],
            "duration_ms": r["duration_ms"],
            "records_in": r["records_in"],
            "records_out": r["records_out"],
            "records_failed": r["records_failed"],
        }
        grouped[key]["steps"].append(step_entry)
        if r["duration_ms"] is not None:
            grouped[key]["total_duration_ms"] += r["duration_ms"]

    result = list(grouped.values())
    # Sort by supplier_code then batch_year for stable display order
    result.sort(key=lambda x: (x.get("supplier_code") or "", x.get("batch_year") or 0))
    return result


@router.get("/dashboard/supplier-stats", tags=["audit"])
def get_supplier_stats(db: Session = Depends(get_db)):
    """Return per-supplier and per-batch clean/quarantine counts from dynamic tables."""
    with db.get_bind().connect() as conn:
        suppliers = conn.execute(
            text("SELECT id, supplier_code FROM suppliers ORDER BY supplier_code")
        ).fetchall()
        batches = conn.execute(
            text("SELECT id, supplier_id, supplier_batch_id FROM supplier_batch ORDER BY supplier_id, id")
        ).fetchall()

    def _parse_year(supplier_batch_id: str) -> Optional[int]:
        for part in (supplier_batch_id or "").split("_"):
            if part.isdigit() and len(part) == 4:
                return int(part)
        return None

    # fetch latest ai_model + communication_pattern per supplier from ai_execution_log
    with db.get_bind().connect() as conn:
        ai_rows = conn.execute(
            text(
                "SELECT supplier_code, ai_model, communication_pattern "
                "FROM ai_execution_log "
                "WHERE id IN ("
                "  SELECT MAX(id) FROM ai_execution_log GROUP BY supplier_code"
                ")"
            )
        ).fetchall()
    ai_info = {r[0]: {"ai_model": r[1], "communication_pattern": r[2]} for r in ai_rows}

    stats = []
    with db.get_bind().connect() as conn:
        for sup in suppliers:
            sc = sup[1]
            clean_table = f"{sc}_clean_data"
            quar_table = f"{sc}_quarantine_data"

            try:
                total_clean = conn.execute(
                    text(f"SELECT COUNT(*) FROM `{clean_table}`")
                ).scalar() or 0
                total_quar = conn.execute(
                    text(f"SELECT COUNT(*) FROM `{quar_table}`")
                ).scalar() or 0
            except Exception:
                total_clean, total_quar = 0, 0

            sup_batches = [b for b in batches if b[1] == sup[0]]
            batch_stats = []
            for b in sup_batches:
                try:
                    bc = conn.execute(
                        text(f"SELECT COUNT(*) FROM `{clean_table}` WHERE supplier_batch_id=:bid"),
                        {"bid": b[0]},
                    ).scalar() or 0
                    bq = conn.execute(
                        text(f"SELECT COUNT(*) FROM `{quar_table}` WHERE supplier_batch_id=:bid"),
                        {"bid": b[0]},
                    ).scalar() or 0
                except Exception:
                    bc, bq = 0, 0
                batch_stats.append({
                    "batch_id": b[0],
                    "batch_name": b[2],
                    "batch_year": _parse_year(b[2]),
                    "clean_count": bc,
                    "quarantine_count": bq,
                })

            ai = ai_info.get(sc, {})
            stats.append({
                "supplier_code": sc,
                "total_clean": total_clean,
                "total_quarantine": total_quar,
                "ai_model": ai.get("ai_model"),
                "communication_pattern": ai.get("communication_pattern"),
                "batches": batch_stats,
            })

    return stats


@router.get("/dashboard/ground-truth", tags=["audit"])
def get_ground_truth(db: Session = Depends(get_db)):
    """Return ground truth error rates per supplier."""
    with db.get_bind().connect() as conn:
        try:
            rows = conn.execute(
                text(
                    "SELECT supplier_code, file_format, expected_error_rate_pct, "
                    "error_types, description FROM supplier_ground_truth ORDER BY supplier_code"
                )
            ).fetchall()
            return [dict(r._mapping) for r in rows]
        except Exception:
            return []


@router.get("/dashboard/ai-metrics", tags=["audit"])
def get_ai_metrics(db: Session = Depends(get_db)):
    """AI ingestion cost / token / timing metrics from ai_execution_log.
    Returns overall totals + breakdowns by model, pattern, model×pattern, and per combo."""
    def agg(conn, group_sql, group_by):
        q = text(f"""
            SELECT {group_sql}
                   COUNT(*)                            AS runs,
                   COALESCE(SUM(tokens_in),0)          AS tokens_in,
                   COALESCE(SUM(tokens_out),0)         AS tokens_out,
                   COALESCE(SUM(estimated_cost_usd),0) AS cost_usd,
                   COALESCE(AVG(duration_ms),0)        AS avg_duration_ms,
                   COALESCE(AVG(rules_mapped),0)       AS avg_rules_mapped,
                   COALESCE(AVG(field_mappings_created),0) AS avg_field_mappings
            FROM ai_execution_log
            {('GROUP BY ' + ', '.join(group_by)) if group_by else ''}
        """)
        out = []
        for r in conn.execute(q).fetchall():
            d = dict(r._mapping)
            d["cost_usd"] = round(float(d["cost_usd"]), 6)
            d["avg_duration_ms"] = int(d["avg_duration_ms"])
            d["avg_rules_mapped"] = round(float(d["avg_rules_mapped"]), 2)
            d["avg_field_mappings"] = round(float(d["avg_field_mappings"]), 2)
            out.append(d)
        return out

    with db.get_bind().connect() as conn:
        try:
            overall = agg(conn, "", [])
            return {
                "overall": overall[0] if overall else {},
                "by_model": agg(conn, "ai_model,", ["ai_model"]),
                "by_pattern": agg(conn, "communication_pattern,", ["communication_pattern"]),
                "by_model_pattern": agg(conn, "ai_model, communication_pattern,",
                                        ["ai_model", "communication_pattern"]),
                "by_combo": agg(conn, "supplier_code,", ["supplier_code"]),
            }
        except Exception as e:
            return {"overall": {}, "by_model": [], "by_pattern": [],
                    "by_model_pattern": [], "by_combo": [], "error": str(e)}
