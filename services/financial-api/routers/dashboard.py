"""
Financial API dashboard endpoints — summary statistics and timeline data
for the ingestion dashboard.
"""
from __future__ import annotations

from typing import List, Optional

from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.orm import Session

from database import get_db

router = APIRouter()


# ── Pydantic response models ───────────────────────────────────────────────────

class SupplierSummary(BaseModel):
    supplier_code: str
    batches: int
    records_published: int
    status: str


class DashboardSummary(BaseModel):
    total_companies: int
    total_records_published: int
    total_batches: int
    suppliers: List[SupplierSummary]


class BatchRecord(BaseModel):
    id: int
    profile_name: str
    supplier_code: str
    supplier_batch_id: int
    version_id: int
    total_records: Optional[int]
    published_records: Optional[int]
    status: str
    started_at: Optional[str]
    completed_at: Optional[str]
    created_at: str


class TimelineEntry(BaseModel):
    supplier_code: str
    fiscal_year: int
    record_count: int


# ── Endpoints ──────────────────────────────────────────────────────────────────

@router.get("/dashboard/summary", response_model=DashboardSummary, tags=["dashboard"])
def get_summary(
    profile: Optional[str] = Query(None, description="Filter by profile_name"),
    db: Session = Depends(get_db),
):
    profile_filter = "WHERE ib.profile_name = :profile" if profile else ""
    params = {"profile": profile} if profile else {}

    with db.get_bind().connect() as conn:
        # Total companies
        total_companies_row = conn.execute(
            text("SELECT COUNT(*) FROM companies")
        ).fetchone()
        total_companies = total_companies_row[0] if total_companies_row else 0

        # Total published records and batches
        agg_sql = f"""
            SELECT
                COUNT(DISTINCT ib.id)               AS total_batches,
                COALESCE(SUM(ib.published_records), 0) AS total_records_published
            FROM ingestion_batches ib
            {profile_filter}
        """
        agg_row = conn.execute(text(agg_sql), params).fetchone()
        total_batches = agg_row[0] if agg_row else 0
        total_records_published = int(agg_row[1]) if agg_row else 0

        # Per-supplier breakdown
        supplier_sql = f"""
            SELECT
                ib.supplier_code,
                COUNT(DISTINCT ib.id)                  AS batches,
                COALESCE(SUM(ib.published_records), 0) AS records_published,
                MAX(ib.status)                         AS latest_status
            FROM ingestion_batches ib
            {profile_filter}
            GROUP BY ib.supplier_code
            ORDER BY ib.supplier_code
        """
        supplier_rows = conn.execute(text(supplier_sql), params).fetchall()

    suppliers = [
        SupplierSummary(
            supplier_code=row[0],
            batches=row[1],
            records_published=int(row[2]),
            status=row[3],
        )
        for row in supplier_rows
    ]

    return DashboardSummary(
        total_companies=total_companies,
        total_records_published=total_records_published,
        total_batches=total_batches,
        suppliers=suppliers,
    )


@router.get("/dashboard/batches", response_model=List[BatchRecord], tags=["dashboard"])
def get_batches(
    profile: Optional[str] = Query(None, description="Filter by profile_name"),
    supplier: Optional[str] = Query(None, description="Filter by supplier_code"),
    db: Session = Depends(get_db),
):
    conditions = []
    params: dict = {}

    if profile:
        conditions.append("profile_name = :profile")
        params["profile"] = profile
    if supplier:
        conditions.append("supplier_code = :supplier")
        params["supplier"] = supplier

    where = ("WHERE " + " AND ".join(conditions)) if conditions else ""

    sql = f"""
        SELECT
            id, profile_name, supplier_code, supplier_batch_id, version_id,
            total_records, published_records, status,
            started_at, completed_at, created_at
        FROM ingestion_batches
        {where}
        ORDER BY id DESC
    """

    with db.get_bind().connect() as conn:
        rows = conn.execute(text(sql), params).fetchall()

    def _fmt(val) -> Optional[str]:
        if val is None:
            return None
        return str(val)

    return [
        BatchRecord(
            id=row[0],
            profile_name=row[1],
            supplier_code=row[2],
            supplier_batch_id=row[3],
            version_id=row[4],
            total_records=row[5],
            published_records=row[6],
            status=row[7],
            started_at=_fmt(row[8]),
            completed_at=_fmt(row[9]),
            created_at=str(row[10]),
        )
        for row in rows
    ]


@router.get("/dashboard/timeline", response_model=List[TimelineEntry], tags=["dashboard"])
def get_timeline(
    profile: Optional[str] = Query(None, description="Filter by profile_name"),
    db: Session = Depends(get_db),
):
    profile_filter = "AND ib.profile_name = :profile" if profile else ""
    params = {"profile": profile} if profile else {}

    sql = f"""
        SELECT
            ib.supplier_code,
            fp.fiscal_year,
            COUNT(DISTINCT fp.id) AS record_count
        FROM financial_periods fp
        JOIN companies c ON fp.company_id = c.id
        JOIN income_statement ins ON ins.period_id = fp.id
        JOIN ingestion_batches ib ON ins.ingestion_batch_id = ib.id
        WHERE fp.fiscal_year IS NOT NULL
          {profile_filter}
        GROUP BY ib.supplier_code, fp.fiscal_year
        ORDER BY ib.supplier_code, fp.fiscal_year
    """

    with db.get_bind().connect() as conn:
        rows = conn.execute(text(sql), params).fetchall()

    return [
        TimelineEntry(
            supplier_code=row[0],
            fiscal_year=row[1],
            record_count=row[2],
        )
        for row in rows
    ]
