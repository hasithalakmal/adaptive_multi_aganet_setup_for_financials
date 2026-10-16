"""
Financial API publish endpoint — receives normalized records from Data Processor
and persists them into the normalized gold zone schema.
"""
from __future__ import annotations

from datetime import datetime
from typing import List, Optional

import re

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, field_validator
from sqlalchemy import text
from sqlalchemy.orm import Session

from database import get_db

router = APIRouter()

# ── Pydantic models ────────────────────────────────────────────────────────────

# Values arriving from the Data Processor are strings pulled from varchar columns.
# Empty / null-ish tokens and formatted numbers (commas, $, %) would otherwise fail
# Pydantic coercion on the typed fields and 422 the whole batch, so normalise first.
_NULL_TOKENS = {"", "N/A", "NA", "NULL", "NONE", "NAN", "-", "--"}
# The only string-typed fields; everything else is numeric (float / int).
_STRING_FIELDS = {
    "ticker", "company_name", "sector", "sub_sector", "country", "exchange",
    "currency", "listing_status", "fiscal_year_end", "period_type",
}


class NormalizedRecord(BaseModel):

    @field_validator("*", mode="before")
    @classmethod
    def _normalise_scalar(cls, v, info):
        """Make validation total: no single bad value should 422 the whole batch.
        Empty/null tokens → None. Numeric fields are coerced; unparseable text → None
        (strings arrive from varchar columns, sometimes malformed, esp. OCR data)."""
        if isinstance(v, str):
            s = v.strip()
            if s == "" or s.upper() in _NULL_TOKENS:
                return None
            if info.field_name not in _STRING_FIELDS:
                cleaned = s.replace(",", "").replace("$", "").replace("%", "").strip()
                try:
                    return float(cleaned)
                except ValueError:
                    return None  # text in a numeric field → drop the value
        return v

    # Company fields
    ticker: Optional[str] = None
    company_name: Optional[str] = None
    sector: Optional[str] = None
    sub_sector: Optional[str] = None
    country: Optional[str] = None
    exchange: Optional[str] = None
    currency: Optional[str] = None
    listing_status: Optional[str] = None

    # Period fields
    fiscal_year: Optional[int] = None
    fiscal_year_end: Optional[str] = None  # "YYYY-MM-DD"
    period_type: Optional[str] = "ANNUAL"

    # Income statement
    revenue: Optional[float] = None
    cost_of_goods_sold: Optional[float] = None
    gross_profit: Optional[float] = None
    operating_expenses: Optional[float] = None
    operating_income: Optional[float] = None
    ebitda: Optional[float] = None
    ebit: Optional[float] = None
    interest_expense: Optional[float] = None
    pretax_income: Optional[float] = None
    tax_expense: Optional[float] = None
    net_income: Optional[float] = None
    eps_basic: Optional[float] = None
    eps_diluted: Optional[float] = None
    shares_outstanding: Optional[float] = None
    dividends_per_share: Optional[float] = None
    gross_margin_pct: Optional[float] = None
    ebitda_margin_pct: Optional[float] = None
    net_margin_pct: Optional[float] = None

    # Balance sheet
    total_assets: Optional[float] = None
    current_assets: Optional[float] = None
    cash_and_equivalents: Optional[float] = None
    short_term_investments: Optional[float] = None
    accounts_receivable: Optional[float] = None
    inventory: Optional[float] = None
    non_current_assets: Optional[float] = None
    property_plant_equip: Optional[float] = None
    goodwill: Optional[float] = None
    intangible_assets: Optional[float] = None
    total_liabilities: Optional[float] = None
    current_liabilities: Optional[float] = None
    accounts_payable: Optional[float] = None
    short_term_debt: Optional[float] = None
    non_current_liabilities: Optional[float] = None
    long_term_debt: Optional[float] = None
    total_equity: Optional[float] = None
    common_stock: Optional[float] = None
    retained_earnings: Optional[float] = None

    # Cash flow
    operating_cash_flow: Optional[float] = None
    capital_expenditures: Optional[float] = None
    free_cash_flow: Optional[float] = None
    investing_cash_flow: Optional[float] = None
    financing_cash_flow: Optional[float] = None
    net_change_in_cash: Optional[float] = None
    depreciation_amortization: Optional[float] = None

    # Company metrics
    market_cap: Optional[float] = None
    enterprise_value: Optional[float] = None
    pe_ratio: Optional[float] = None
    pb_ratio: Optional[float] = None
    ps_ratio: Optional[float] = None
    ev_ebitda: Optional[float] = None
    debt_to_equity: Optional[float] = None
    current_ratio: Optional[float] = None
    quick_ratio: Optional[float] = None
    return_on_equity: Optional[float] = None
    return_on_assets: Optional[float] = None
    return_on_invested_capital: Optional[float] = None
    revenue_growth_yoy: Optional[float] = None
    earnings_growth_yoy: Optional[float] = None


class PublishRequest(BaseModel):
    supplier_batch_id: int
    supplier_code: str
    profile_name: str
    records: List[NormalizedRecord]


class PublishResponse(BaseModel):
    ingestion_batch_id: int
    published_records: int
    status: str


# ── Field groups ───────────────────────────────────────────────────────────────

_INCOME_FIELDS = [
    "revenue", "cost_of_goods_sold", "gross_profit", "operating_expenses",
    "operating_income", "ebitda", "ebit", "interest_expense", "pretax_income",
    "tax_expense", "net_income", "eps_basic", "eps_diluted", "shares_outstanding",
    "dividends_per_share", "gross_margin_pct", "ebitda_margin_pct", "net_margin_pct",
]

_BALANCE_FIELDS = [
    "total_assets", "current_assets", "cash_and_equivalents", "short_term_investments",
    "accounts_receivable", "inventory", "non_current_assets", "property_plant_equip",
    "goodwill", "intangible_assets", "total_liabilities", "current_liabilities",
    "accounts_payable", "short_term_debt", "non_current_liabilities", "long_term_debt",
    "total_equity", "common_stock", "retained_earnings",
]

_CASHFLOW_FIELDS = [
    "operating_cash_flow", "capital_expenditures", "free_cash_flow",
    "investing_cash_flow", "financing_cash_flow", "net_change_in_cash",
    "depreciation_amortization",
]

_METRICS_FIELDS = [
    "market_cap", "enterprise_value", "pe_ratio", "pb_ratio", "ps_ratio",
    "ev_ebitda", "debt_to_equity", "current_ratio", "quick_ratio",
    "return_on_equity", "return_on_assets", "return_on_invested_capital",
    "revenue_growth_yoy", "earnings_growth_yoy",
]

# ── Helpers ────────────────────────────────────────────────────────────────────

_VALID_LISTING_STATUSES = {"LISTED", "PRIVATE", "DELISTED", "UNKNOWN"}
_VALID_PERIOD_TYPES = {"ANNUAL", "Q1", "Q2", "Q3", "Q4"}


def _safe_float(val) -> Optional[float]:
    if val is None or val == "":
        return None
    try:
        return float(val)
    except (TypeError, ValueError):
        return None


def _safe_int(val) -> Optional[int]:
    if val is None or val == "":
        return None
    try:
        return int(val)
    except (TypeError, ValueError):
        return None


def _normalise_listing_status(val: Optional[str]) -> str:
    if val and val.upper() in _VALID_LISTING_STATUSES:
        return val.upper()
    return "UNKNOWN"


def _normalise_period_type(val: str) -> str:
    if val and val.upper() in _VALID_PERIOD_TYPES:
        return val.upper()
    return "ANNUAL"


# ── Upsert helpers (each takes an open connection) ────────────────────────────

def _upsert_ingestion_batch(conn, supplier_batch_id: int, supplier_code: str,
                             profile_name: str) -> int:
    conn.execute(
        text("""
            INSERT IGNORE INTO ingestion_batches
                (profile_name, supplier_code, supplier_batch_id, version_id, status, started_at)
            VALUES
                (:profile_name, :supplier_code, :supplier_batch_id, 1, 'PENDING', NOW())
        """),
        {
            "profile_name": profile_name,
            "supplier_code": supplier_code,
            "supplier_batch_id": supplier_batch_id,
        },
    )
    conn.commit()
    row = conn.execute(
        text("SELECT id FROM ingestion_batches WHERE supplier_batch_id = :sid AND version_id = 1"),
        {"sid": supplier_batch_id},
    ).fetchone()
    if row is None:
        raise RuntimeError(f"Could not resolve ingestion_batch for supplier_batch_id={supplier_batch_id}")
    return row[0]


def _upsert_company(conn, rec: NormalizedRecord) -> int:
    ticker = (rec.ticker or "").strip() or None
    company_name = (rec.company_name or "").strip() or None

    listing_status = _normalise_listing_status(rec.listing_status)

    if ticker:
        conn.execute(
            text("""
                INSERT IGNORE INTO companies
                    (ticker, company_name, sector, sub_sector, country, exchange,
                     currency, listing_status)
                VALUES
                    (:ticker, :company_name, :sector, :sub_sector, :country, :exchange,
                     :currency, :listing_status)
            """),
            {
                "ticker": ticker,
                "company_name": company_name or ticker,
                "sector": rec.sector,
                "sub_sector": rec.sub_sector,
                "country": rec.country,
                "exchange": rec.exchange,
                "currency": rec.currency or "USD",
                "listing_status": listing_status,
            },
        )
        conn.commit()
        row = conn.execute(
            text("SELECT id FROM companies WHERE ticker = :ticker"),
            {"ticker": ticker},
        ).fetchone()
        return row[0]

    # No ticker — look up by name
    row = conn.execute(
        text("SELECT id FROM companies WHERE company_name = :name LIMIT 1"),
        {"name": company_name},
    ).fetchone()
    if row:
        return row[0]

    result = conn.execute(
        text("""
            INSERT INTO companies
                (company_name, sector, sub_sector, country, exchange, currency, listing_status)
            VALUES
                (:company_name, :sector, :sub_sector, :country, :exchange, :currency, :listing_status)
        """),
        {
            "company_name": company_name,
            "sector": rec.sector,
            "sub_sector": rec.sub_sector,
            "country": rec.country,
            "exchange": rec.exchange,
            "currency": rec.currency or "USD",
            "listing_status": listing_status,
        },
    )
    conn.commit()
    return result.lastrowid


def _upsert_financial_period(conn, company_id: int, rec: NormalizedRecord) -> int:
    fiscal_year = _safe_int(rec.fiscal_year)
    period_type = _normalise_period_type(rec.period_type)

    conn.execute(
        text("""
            INSERT IGNORE INTO financial_periods
                (company_id, fiscal_year, fiscal_year_end, period_type)
            VALUES
                (:company_id, :fiscal_year, :fiscal_year_end, :period_type)
        """),
        {
            "company_id": company_id,
            "fiscal_year": fiscal_year,
            "fiscal_year_end": rec.fiscal_year_end or None,
            "period_type": period_type,
        },
    )
    conn.commit()
    row = conn.execute(
        text("""
            SELECT id FROM financial_periods
            WHERE company_id = :company_id
              AND fiscal_year = :fiscal_year
              AND period_type = :period_type
        """),
        {"company_id": company_id, "fiscal_year": fiscal_year, "period_type": period_type},
    ).fetchone()
    return row[0]


def _build_on_dup_update(fields: List[str]) -> str:
    return ", ".join(f"`{f}` = COALESCE(VALUES(`{f}`), `{f}`)" for f in fields)


def _upsert_financial_table(conn, table: str, unique_key_col: str, period_id: int,
                             ingestion_batch_id: int, fields: List[str],
                             rec: NormalizedRecord) -> None:
    values = {f: _safe_float(getattr(rec, f, None)) for f in fields}
    non_null = {k: v for k, v in values.items() if v is not None}
    if not non_null:
        return

    col_list = ", ".join(f"`{f}`" for f in fields)
    placeholder_list = ", ".join(f":{f}" for f in fields)
    on_dup = _build_on_dup_update(fields)

    params = {"period_id": period_id, "ingestion_batch_id": ingestion_batch_id}
    params.update(values)

    conn.execute(
        text(f"""
            INSERT INTO `{table}`
                (period_id, ingestion_batch_id, {col_list})
            VALUES
                (:period_id, :ingestion_batch_id, {placeholder_list})
            ON DUPLICATE KEY UPDATE
                {on_dup}
        """),
        params,
    )


# ── Endpoint ───────────────────────────────────────────────────────────────────

_BATCH_SIZE = 1000


@router.post("/publish", response_model=PublishResponse, tags=["publish"])
def publish_records(body: PublishRequest, db: Session = Depends(get_db)):
    if not body.records:
        # Still need to create a batch record even with 0 records
        with db.get_bind().connect() as conn:
            batch_id = _upsert_ingestion_batch(
                conn, body.supplier_batch_id, body.supplier_code, body.profile_name
            )
            conn.execute(
                text("""
                    UPDATE ingestion_batches
                    SET status = 'COMPLETED', published_records = 0,
                        total_records = 0, completed_at = NOW()
                    WHERE id = :bid
                """),
                {"bid": batch_id},
            )
            conn.commit()
        return PublishResponse(ingestion_batch_id=batch_id, published_records=0, status="COMPLETED")

    published = 0
    batch_id: int = 0

    with db.get_bind().connect() as conn:
        batch_id = _upsert_ingestion_batch(
            conn, body.supplier_batch_id, body.supplier_code, body.profile_name
        )

        for chunk_start in range(0, len(body.records), _BATCH_SIZE):
            chunk = body.records[chunk_start: chunk_start + _BATCH_SIZE]

            for rec in chunk:
                ticker = (rec.ticker or "").strip() or None
                company_name = (rec.company_name or "").strip() or None

                if not ticker and not company_name:
                    # Cannot identify company — skip record
                    continue

                fiscal_year = _safe_int(rec.fiscal_year)
                if fiscal_year is None:
                    # No period information — skip record
                    continue

                try:
                    company_id = _upsert_company(conn, rec)
                    period_id = _upsert_financial_period(conn, company_id, rec)

                    _upsert_financial_table(
                        conn, "income_statement", "uk_income",
                        period_id, batch_id, _INCOME_FIELDS, rec
                    )
                    _upsert_financial_table(
                        conn, "balance_sheet", "uk_balance",
                        period_id, batch_id, _BALANCE_FIELDS, rec
                    )
                    _upsert_financial_table(
                        conn, "cash_flow_statement", "uk_cashflow",
                        period_id, batch_id, _CASHFLOW_FIELDS, rec
                    )
                    _upsert_financial_table(
                        conn, "company_metrics", "uk_metrics",
                        period_id, batch_id, _METRICS_FIELDS, rec
                    )

                    published += 1
                except Exception as exc:
                    # Log and continue rather than aborting the whole batch
                    print(f"[publish] Skipping record (ticker={ticker}, company={company_name}): {exc}")
                    continue

            conn.commit()

        # Finalise ingestion batch
        conn.execute(
            text("""
                UPDATE ingestion_batches
                SET status = 'COMPLETED',
                    total_records = :total,
                    published_records = :published,
                    completed_at = NOW()
                WHERE id = :bid
            """),
            {"total": len(body.records), "published": published, "bid": batch_id},
        )
        conn.commit()

    return PublishResponse(
        ingestion_batch_id=batch_id,
        published_records=published,
        status="COMPLETED",
    )
