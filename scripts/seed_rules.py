#!/usr/bin/env python3
"""
Seed script for ESU Adaptive Multi-Agent Financial Data Pipeline.

Registers validation rules, transformation rules, supplier rule associations,
and supplier field mappings for all 8 suppliers.

Usage:
    python scripts/seed_rules.py

Requirements: requests, pymysql
"""

import json
import logging
import os
import sys
from pathlib import Path

import requests

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

VS_URL = "http://localhost:8002/api/v1"   # Validation Service
TS_URL = "http://localhost:8003/api/v1"   # Transformation Service
DP_URL = "http://localhost:8004/api/v1"   # Data Processor

REPO_ROOT = Path(__file__).parent.parent
RULE_SCRIPTS_DIR = REPO_ROOT / "services" / "validation-service" / "rule_scripts"
TRANSFORM_SCRIPTS_DIR = REPO_ROOT / "services" / "transformation-service" / "transform_scripts"

DB_HOST = "127.0.0.1"
DB_PORT = 3306
DB_NAME = "esu_data_processor_db"
DB_USER = "root"
DB_PASS = "esu_root_pass"

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
log = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Helper: idempotent HTTP helpers
# ---------------------------------------------------------------------------


def get_existing_rule(rule_key: str) -> bool:
    """Return True if the validation rule already exists."""
    resp = requests.get(f"{VS_URL}/rules/{rule_key}", timeout=10)
    return resp.status_code == 200


def register_validation_rule(rule_key: str, rule_type: str, description: str, params: list) -> None:
    """Register a validation rule + upload its Python script (idempotent)."""
    if get_existing_rule(rule_key):
        log.info(f"[VS] Rule already exists: {rule_key}")
        return

    script_path = RULE_SCRIPTS_DIR / f"{rule_key}.py"
    if not script_path.exists():
        log.warning(f"[VS] Script not found, skipping: {script_path}")
        return

    with open(script_path, "rb") as fh:
        resp = requests.post(
            f"{VS_URL}/rules",
            data={
                "rule_key": rule_key,
                "rule_description": description,
                "type": rule_type,
                "params": json.dumps(params),
            },
            files={"python_file": (f"{rule_key}.py", fh, "text/plain")},
            timeout=30,
        )
    if resp.status_code == 201:
        log.info(f"[VS] Registered rule: {rule_key}")
    elif resp.status_code == 409:
        log.info(f"[VS] Rule already exists (race): {rule_key}")
    else:
        log.error(f"[VS] Failed to register {rule_key}: {resp.status_code} {resp.text}")


def get_existing_transformation(key: str) -> bool:
    """Return True if the transformation already exists."""
    resp = requests.get(f"{TS_URL}/transformations/{key}", timeout=10)
    return resp.status_code == 200


def register_transformation(key: str, t_type: str, description: str, input_params: list, output_params: list) -> None:
    """Register a transformation + upload its Python script (idempotent)."""
    if get_existing_transformation(key):
        log.info(f"[TS] Transformation already exists: {key}")
        return

    script_path = TRANSFORM_SCRIPTS_DIR / f"{key}.py"
    if not script_path.exists():
        log.warning(f"[TS] Script not found, skipping: {script_path}")
        return

    with open(script_path, "rb") as fh:
        resp = requests.post(
            f"{TS_URL}/transformations",
            data={
                "transformation_key": key,
                "description": description,
                "type": t_type,
                "input_params": json.dumps(input_params),
                "output_params": json.dumps(output_params),
            },
            files={"python_file": (f"{key}.py", fh, "text/plain")},
            timeout=30,
        )
    if resp.status_code == 201:
        log.info(f"[TS] Registered transformation: {key}")
    elif resp.status_code == 409:
        log.info(f"[TS] Transformation already exists (race): {key}")
    else:
        log.error(f"[TS] Failed to register {key}: {resp.status_code} {resp.text}")


# ---------------------------------------------------------------------------
# Helper: supplier / batch (DP)
# ---------------------------------------------------------------------------


def get_or_create_dp_supplier(supplier_code: str) -> int:
    resp = requests.get(f"{DP_URL}/suppliers", timeout=10)
    resp.raise_for_status()
    for s in resp.json():
        if s["supplier_code"] == supplier_code.lower():
            return s["id"]
    # Create
    resp2 = requests.post(f"{DP_URL}/suppliers", json={"supplier_name": supplier_code}, timeout=10)
    if resp2.status_code in (201, 200):
        return resp2.json()["id"]
    if resp2.status_code == 409:
        # Retry fetch
        resp3 = requests.get(f"{DP_URL}/suppliers", timeout=10)
        for s in resp3.json():
            if s["supplier_code"] == supplier_code.lower():
                return s["id"]
    resp2.raise_for_status()


def get_existing_dp_rules(supplier_id: int) -> list:
    resp = requests.get(f"{DP_URL}/supplier-rules", params={"supplier_id": supplier_id}, timeout=10)
    resp.raise_for_status()
    return resp.json()


def register_supplier_rules(supplier_id: int, country: str, rules: list) -> None:
    """Register supplier rules. Checks for duplicates by key_name."""
    existing = get_existing_dp_rules(supplier_id)
    existing_keys = {r["key_name"] for r in existing}

    new_rules = [r for r in rules if r["key_name"] not in existing_keys]
    if not new_rules:
        log.info(f"[DP] All rules already exist for supplier_id={supplier_id}")
        return

    resp = requests.post(
        f"{DP_URL}/supplier-rules",
        json={"supplier_id": supplier_id, "country": country, "rules": new_rules},
        timeout=30,
    )
    if resp.status_code == 201:
        log.info(f"[DP] Registered {len(new_rules)} rules for supplier_id={supplier_id}")
    else:
        log.error(f"[DP] Failed supplier rules for supplier_id={supplier_id}: {resp.status_code} {resp.text}")


# ---------------------------------------------------------------------------
# Helper: field mappings (direct MySQL)
# ---------------------------------------------------------------------------


def seed_field_mappings(conn, supplier_code: str, mappings: list) -> None:
    """
    Insert supplier_field_mapping rows idempotently.
    mappings: list of dicts with keys:
        supplier_field, target_table, target_column, data_type,
        unit_multiplier (optional, default 1)
    """
    cursor = conn.cursor()
    # Check if table exists
    cursor.execute(
        "SELECT COUNT(*) FROM information_schema.tables "
        "WHERE table_schema = %s AND table_name = 'supplier_field_mapping'",
        (DB_NAME,),
    )
    if cursor.fetchone()[0] == 0:
        log.warning("[DB] supplier_field_mapping table does not exist — skipping field mapping seeding")
        cursor.close()
        return

    for m in mappings:
        cursor.execute(
            "SELECT id FROM supplier_field_mapping WHERE supplier_code = %s AND supplier_field = %s",
            (supplier_code, m["supplier_field"]),
        )
        if cursor.fetchone():
            continue  # Already exists
        cursor.execute(
            """
            INSERT INTO supplier_field_mapping
                (supplier_code, supplier_field, gold_zone_table, gold_zone_field, data_type, unit_multiplier)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (
                supplier_code,
                m["supplier_field"],
                m["target_table"],
                m["target_column"],
                m["data_type"],
                m.get("unit_multiplier", 1),
            ),
        )
        log.info(f"[DB] Inserted field mapping: {supplier_code}.{m['supplier_field']} -> {m['target_table']}.{m['target_column']}")
    conn.commit()
    cursor.close()


# ---------------------------------------------------------------------------
# Rule definitions
# ---------------------------------------------------------------------------

VALIDATION_RULES = [
    {
        "rule_key": "not_null_check",
        "type": "SINGLE_FIELD",
        "description": "Fails if value is null, empty string, or 'None'",
        "params": [{"name": "value", "data_type": "TEXT", "is_required": True, "index_number": 0}],
    },
    {
        "rule_key": "positive_value_check",
        "type": "SINGLE_FIELD",
        "description": "Fails if value is not greater than zero",
        "params": [{"name": "value", "data_type": "DECIMAL", "is_required": True, "index_number": 0}],
    },
    {
        "rule_key": "numeric_range_check",
        "type": "MULTI_FIELD",
        "description": "Fails if value is not within [min_val, max_val]",
        "params": [
            {"name": "value", "data_type": "DECIMAL", "is_required": True, "index_number": 0},
            {"name": "min_val", "data_type": "DECIMAL", "is_required": True, "index_number": 1},
            {"name": "max_val", "data_type": "DECIMAL", "is_required": True, "index_number": 2},
        ],
    },
    {
        "rule_key": "year_range_check",
        "type": "SINGLE_FIELD",
        "description": "Fails if year is not in range 2010-2030",
        "params": [{"name": "value", "data_type": "INT", "is_required": True, "index_number": 0}],
    },
    {
        "rule_key": "ticker_format_check",
        "type": "SINGLE_FIELD",
        "description": "Fails if ticker is not 1-10 alphanumeric/dot/hyphen characters",
        "params": [{"name": "value", "data_type": "TEXT", "is_required": True, "index_number": 0}],
    },
    {
        "rule_key": "gross_profit_consistency",
        "type": "MULTI_FIELD",
        "description": "Fails if gross_profit != revenue - cogs (within 1% tolerance)",
        "params": [
            {"name": "revenue", "data_type": "DECIMAL", "is_required": True, "index_number": 0},
            {"name": "cogs", "data_type": "DECIMAL", "is_required": True, "index_number": 1},
            {"name": "gross_profit", "data_type": "DECIMAL", "is_required": True, "index_number": 2},
        ],
    },
    {
        "rule_key": "percentage_range_check",
        "type": "SINGLE_FIELD",
        "description": "Fails if percentage value is not in range [-100, 100]",
        "params": [{"name": "value", "data_type": "DECIMAL", "is_required": True, "index_number": 0}],
    },
    {
        "rule_key": "balance_sheet_check",
        "type": "MULTI_FIELD",
        "description": "Fails if |assets - liabilities - equity| / assets > 5%",
        "params": [
            {"name": "assets", "data_type": "DECIMAL", "is_required": True, "index_number": 0},
            {"name": "liabilities", "data_type": "DECIMAL", "is_required": True, "index_number": 1},
            {"name": "equity", "data_type": "DECIMAL", "is_required": True, "index_number": 2},
        ],
    },
]

TRANSFORMATION_RULES = [
    {
        "key": "uppercase_ticker",
        "type": "SINGLE_FIELD",
        "description": "Converts ticker to uppercase and trims whitespace",
        "input_params": [{"name": "ticker", "data_type": "TEXT", "is_required": True, "index_number": 0}],
        "output_params": [{"name": "ticker", "data_type": "TEXT", "index_number": 0}],
    },
    {
        "key": "trim_string",
        "type": "SINGLE_FIELD",
        "description": "Trims leading/trailing whitespace from a string value",
        "input_params": [{"name": "value", "data_type": "TEXT", "is_required": True, "index_number": 0}],
        "output_params": [{"name": "value", "data_type": "TEXT", "index_number": 0}],
    },
    {
        "key": "safe_parse_year",
        "type": "SINGLE_FIELD",
        "description": "Extracts a 4-digit year from various date/year string formats",
        "input_params": [{"name": "date_or_year", "data_type": "TEXT", "is_required": True, "index_number": 0}],
        "output_params": [{"name": "fiscal_year", "data_type": "INT", "index_number": 0}],
    },
    {
        "key": "normalize_percentage",
        "type": "SINGLE_FIELD",
        "description": "Normalizes percentages: divides by 100 if value > 1 (handles both 42 and 0.42 formats)",
        "input_params": [{"name": "value", "data_type": "DECIMAL", "is_required": True, "index_number": 0}],
        "output_params": [{"name": "value", "data_type": "DECIMAL", "index_number": 0}],
    },
    {
        "key": "multiply_millions",
        "type": "SINGLE_FIELD",
        "description": "Multiplies a value by 1,000,000 (for USD_M to USD conversion)",
        "input_params": [{"name": "value", "data_type": "DECIMAL", "is_required": True, "index_number": 0}],
        "output_params": [{"name": "value", "data_type": "DECIMAL", "index_number": 0}],
    },
]

# ---------------------------------------------------------------------------
# Supplier rule associations
# ---------------------------------------------------------------------------

SUPPLIER_RULES = {
    "quantfeed": {
        "country": "US",
        "rules": [
            {"type": "TRANSFORM", "key_name": "uppercase_ticker", "index_number": 1, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "ticker", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "ticker_format_check", "index_number": 2, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "ticker", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "not_null_check", "index_number": 3, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "company_name", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "year_range_check", "index_number": 4, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "fiscal_year", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "positive_value_check", "index_number": 5, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "revenue_usd_m", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "positive_value_check", "index_number": 6, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "total_assets_usd_m", "index_number": 0}]},
        ],
    },
    "northstar": {
        "country": "US",
        # File manager normalises CSV headers to lowercase — field names must match
        "rules": [
            {"type": "TRANSFORM", "key_name": "uppercase_ticker", "index_number": 1, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "ticker", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "not_null_check", "index_number": 2, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "companyname", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "year_range_check", "index_number": 3, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "reportyear", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "positive_value_check", "index_number": 4, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "sales", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "percentage_range_check", "index_number": 5, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "grossmarginpct", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "percentage_range_check", "index_number": 6, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "netmarginpct", "index_number": 0}]},
        ],
    },
    "eurometrics": {
        "country": "EU",
        "rules": [
            {"type": "VALIDATE", "key_name": "not_null_check", "index_number": 1, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "organisation_name", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "positive_value_check", "index_number": 2, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "total_assets", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "balance_sheet_check", "index_number": 3, "is_active": True,
             "params": [
                 {"type": "INPUT", "field_name": "total_assets", "index_number": 0},
                 {"type": "INPUT", "field_name": "total_liabilities", "index_number": 1},
                 {"type": "INPUT", "field_name": "shareholders_equity", "index_number": 2},
             ]},
        ],
    },
    "asialink": {
        "country": "AS",
        "rules": [
            {"type": "VALIDATE", "key_name": "not_null_check", "index_number": 1, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "company_full_name", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "positive_value_check", "index_number": 2, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "turnover", "index_number": 0}]},
            {"type": "TRANSFORM", "key_name": "safe_parse_year", "index_number": 3, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "fiscal_year_end", "index_number": 0}]},
        ],
    },
    "premium_fundamentals": {
        "country": "US",
        # XLSX headers normalised to lowercase with underscores by file manager
        "rules": [
            {"type": "TRANSFORM", "key_name": "uppercase_ticker", "index_number": 1, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "ticker", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "ticker_format_check", "index_number": 2, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "ticker", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "not_null_check", "index_number": 3, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "company", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "year_range_check", "index_number": 4, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "year", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "positive_value_check", "index_number": 5, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "revenue_m_usd", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "positive_value_check", "index_number": 6, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "total_assets_m_usd", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "balance_sheet_check", "index_number": 7, "is_active": True,
             "params": [
                 {"type": "INPUT", "field_name": "total_assets_m_usd", "index_number": 0},
                 {"type": "INPUT", "field_name": "total_liabilities_m_usd", "index_number": 1},
                 {"type": "INPUT", "field_name": "equity_m_usd", "index_number": 2},
             ]},
            {"type": "VALIDATE", "key_name": "percentage_range_check", "index_number": 8, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "tax_rate_pct", "index_number": 0}]},
        ],
    },
    "emerging_edge": {
        "country": "EM",
        # XLSX headers already lowercase with underscores
        "rules": [
            {"type": "VALIDATE", "key_name": "not_null_check", "index_number": 1, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "company_name", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "year_range_check", "index_number": 2, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "reporting_year", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "positive_value_check", "index_number": 3, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "total_assets", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "balance_sheet_check", "index_number": 4, "is_active": True,
             "params": [
                 {"type": "INPUT", "field_name": "total_assets", "index_number": 0},
                 {"type": "INPUT", "field_name": "total_liabilities", "index_number": 1},
                 {"type": "INPUT", "field_name": "total_equity", "index_number": 2},
             ]},
            {"type": "VALIDATE", "key_name": "not_null_check", "index_number": 5, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "currency", "index_number": 0}]},
        ],
    },
    "alpha_reports": {
        "country": "US",
        # PDF headers normalised to lowercase; camelCase loses separators (CompanyName → companyname)
        "rules": [
            {"type": "TRANSFORM", "key_name": "uppercase_ticker", "index_number": 1, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "ticker", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "ticker_format_check", "index_number": 2, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "ticker", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "not_null_check", "index_number": 3, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "companyname", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "year_range_check", "index_number": 4, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "reportingyear", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "positive_value_check", "index_number": 5, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "revenue_usd_m", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "percentage_range_check", "index_number": 6, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "grossmargin_pct", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "percentage_range_check", "index_number": 7, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "netmargin_pct", "index_number": 0}]},
        ],
    },
    "snapshotdb": {
        "country": "GCC",
        # JPEG OCR headers normalised: spaces → underscores, lowercase
        "rules": [
            {"type": "VALIDATE", "key_name": "not_null_check", "index_number": 1, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "company_name", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "year_range_check", "index_number": 2, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "year", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "positive_value_check", "index_number": 3, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "total_assets", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "positive_value_check", "index_number": 4, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "total_revenue", "index_number": 0}]},
            {"type": "VALIDATE", "key_name": "not_null_check", "index_number": 5, "is_active": True,
             "params": [{"type": "INPUT", "field_name": "currency", "index_number": 0}]},
        ],
    },
}

# ---------------------------------------------------------------------------
# Field mappings per supplier
# ---------------------------------------------------------------------------

FIELD_MAPPINGS = {
    "quantfeed": [
        {"supplier_field": "ticker", "target_table": "companies", "target_column": "ticker", "data_type": "VARCHAR"},
        {"supplier_field": "company_name", "target_table": "companies", "target_column": "company_name", "data_type": "VARCHAR"},
        {"supplier_field": "sector", "target_table": "companies", "target_column": "sector", "data_type": "VARCHAR"},
        {"supplier_field": "sub_sector", "target_table": "companies", "target_column": "sub_sector", "data_type": "VARCHAR"},
        {"supplier_field": "country", "target_table": "companies", "target_column": "country", "data_type": "VARCHAR"},
        {"supplier_field": "exchange", "target_table": "companies", "target_column": "exchange", "data_type": "VARCHAR"},
        {"supplier_field": "fiscal_year", "target_table": "income_statement", "target_column": "fiscal_year", "data_type": "INT"},
        {"supplier_field": "revenue_usd_m", "target_table": "income_statement", "target_column": "revenue", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "cost_of_goods_usd_m", "target_table": "income_statement", "target_column": "cost_of_goods_sold", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "gross_profit_usd_m", "target_table": "income_statement", "target_column": "gross_profit", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "operating_expenses_usd_m", "target_table": "income_statement", "target_column": "operating_expenses", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "ebitda_usd_m", "target_table": "income_statement", "target_column": "ebitda", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "ebit_usd_m", "target_table": "income_statement", "target_column": "ebit", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "interest_expense_usd_m", "target_table": "income_statement", "target_column": "interest_expense", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "pretax_income_usd_m", "target_table": "income_statement", "target_column": "pretax_income", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "tax_expense_usd_m", "target_table": "income_statement", "target_column": "tax_expense", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "net_income_usd_m", "target_table": "income_statement", "target_column": "net_income", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "eps_basic", "target_table": "income_statement", "target_column": "eps_basic", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "eps_diluted", "target_table": "income_statement", "target_column": "eps_diluted", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "shares_outstanding_m", "target_table": "income_statement", "target_column": "shares_outstanding", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "dividends_per_share", "target_table": "income_statement", "target_column": "dividends_per_share", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "total_assets_usd_m", "target_table": "balance_sheet", "target_column": "total_assets", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "current_assets_usd_m", "target_table": "balance_sheet", "target_column": "current_assets", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "total_liabilities_usd_m", "target_table": "balance_sheet", "target_column": "total_liabilities", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "current_liabilities_usd_m", "target_table": "balance_sheet", "target_column": "current_liabilities", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "total_equity_usd_m", "target_table": "balance_sheet", "target_column": "total_equity", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "total_debt_usd_m", "target_table": "balance_sheet", "target_column": "long_term_debt", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "cash_usd_m", "target_table": "balance_sheet", "target_column": "cash_and_equivalents", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "operating_cf_usd_m", "target_table": "cash_flow_statement", "target_column": "operating_cash_flow", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "investing_cf_usd_m", "target_table": "cash_flow_statement", "target_column": "investing_cash_flow", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "financing_cf_usd_m", "target_table": "cash_flow_statement", "target_column": "financing_cash_flow", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "capex_usd_m", "target_table": "cash_flow_statement", "target_column": "capital_expenditures", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "market_cap_usd_m", "target_table": "company_metrics", "target_column": "market_cap", "data_type": "DECIMAL", "unit_multiplier": 1},
    ],
    "northstar": [
        {"supplier_field": "Ticker", "target_table": "companies", "target_column": "ticker", "data_type": "VARCHAR"},
        {"supplier_field": "CompanyName", "target_table": "companies", "target_column": "company_name", "data_type": "VARCHAR"},
        {"supplier_field": "Sector", "target_table": "companies", "target_column": "sector", "data_type": "VARCHAR"},
        {"supplier_field": "Country", "target_table": "companies", "target_column": "country", "data_type": "VARCHAR"},
        {"supplier_field": "ReportYear", "target_table": "income_statement", "target_column": "fiscal_year", "data_type": "INT"},
        {"supplier_field": "Sales", "target_table": "income_statement", "target_column": "revenue", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "GrossProfit", "target_table": "income_statement", "target_column": "gross_profit", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "OperatingIncome", "target_table": "income_statement", "target_column": "operating_income", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "EBITDA", "target_table": "income_statement", "target_column": "ebitda", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "NetIncome", "target_table": "income_statement", "target_column": "net_income", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "EPS", "target_table": "income_statement", "target_column": "eps_basic", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "GrossMarginPct", "target_table": "income_statement", "target_column": "gross_margin_pct", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "NetMarginPct", "target_table": "income_statement", "target_column": "net_margin_pct", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "MarketCap", "target_table": "company_metrics", "target_column": "market_cap", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "PE_Ratio", "target_table": "company_metrics", "target_column": "pe_ratio", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "PB_Ratio", "target_table": "company_metrics", "target_column": "pb_ratio", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "PS_Ratio", "target_table": "company_metrics", "target_column": "ps_ratio", "data_type": "DECIMAL", "unit_multiplier": 1},
    ],
    "eurometrics": [
        {"supplier_field": "organisation_name", "target_table": "companies", "target_column": "company_name", "data_type": "VARCHAR"},
        {"supplier_field": "sector_code", "target_table": "companies", "target_column": "sector", "data_type": "VARCHAR"},
        {"supplier_field": "country_iso", "target_table": "companies", "target_column": "country", "data_type": "VARCHAR"},
        {"supplier_field": "reporting_currency", "target_table": "companies", "target_column": "currency", "data_type": "VARCHAR"},
        {"supplier_field": "reporting_period", "target_table": "income_statement", "target_column": "fiscal_year", "data_type": "INT"},
        {"supplier_field": "total_assets", "target_table": "balance_sheet", "target_column": "total_assets", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "intangible_assets", "target_table": "balance_sheet", "target_column": "intangible_assets", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "current_assets", "target_table": "balance_sheet", "target_column": "current_assets", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "cash_and_equivalents", "target_table": "balance_sheet", "target_column": "cash_and_equivalents", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "total_liabilities", "target_table": "balance_sheet", "target_column": "total_liabilities", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "long_term_debt", "target_table": "balance_sheet", "target_column": "long_term_debt", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "short_term_debt", "target_table": "balance_sheet", "target_column": "short_term_debt", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "current_liabilities", "target_table": "balance_sheet", "target_column": "current_liabilities", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "shareholders_equity", "target_table": "balance_sheet", "target_column": "total_equity", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "retained_earnings", "target_table": "balance_sheet", "target_column": "retained_earnings", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "cash_from_operations", "target_table": "cash_flow_statement", "target_column": "operating_cash_flow", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "cash_from_investments", "target_table": "cash_flow_statement", "target_column": "investing_cash_flow", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "cash_from_financing", "target_table": "cash_flow_statement", "target_column": "financing_cash_flow", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "net_change_in_cash", "target_table": "cash_flow_statement", "target_column": "net_change_in_cash", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "capital_expenditure", "target_table": "cash_flow_statement", "target_column": "capital_expenditures", "data_type": "DECIMAL", "unit_multiplier": 1},
    ],
    "asialink": [
        {"supplier_field": "company_full_name", "target_table": "companies", "target_column": "company_name", "data_type": "VARCHAR"},
        {"supplier_field": "industry_classification", "target_table": "companies", "target_column": "sector", "data_type": "VARCHAR"},
        {"supplier_field": "nation", "target_table": "companies", "target_column": "country", "data_type": "VARCHAR"},
        {"supplier_field": "reporting_currency", "target_table": "companies", "target_column": "currency", "data_type": "VARCHAR"},
        {"supplier_field": "fiscal_year_end", "target_table": "income_statement", "target_column": "fiscal_year_end", "data_type": "DATE"},
        {"supplier_field": "turnover", "target_table": "income_statement", "target_column": "revenue", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "cost_of_sales", "target_table": "income_statement", "target_column": "cost_of_goods_sold", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "gross_earnings", "target_table": "income_statement", "target_column": "gross_profit", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "selling_general_admin", "target_table": "income_statement", "target_column": "operating_expenses", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "profit_before_interest_tax", "target_table": "income_statement", "target_column": "ebit", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "finance_costs", "target_table": "income_statement", "target_column": "interest_expense", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "profit_before_tax", "target_table": "income_statement", "target_column": "pretax_income", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "tax_charge", "target_table": "income_statement", "target_column": "tax_expense", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "profit_after_tax", "target_table": "income_statement", "target_column": "net_income", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "basic_earnings_per_share", "target_table": "income_statement", "target_column": "eps_basic", "data_type": "DECIMAL", "unit_multiplier": 1},
    ],
    "premium_fundamentals": [
        {"supplier_field": "ticker",               "target_table": "companies",          "target_column": "ticker",             "data_type": "VARCHAR"},
        {"supplier_field": "company",              "target_table": "companies",          "target_column": "company_name",       "data_type": "VARCHAR"},
        {"supplier_field": "exchange",             "target_table": "companies",          "target_column": "exchange",           "data_type": "VARCHAR"},
        {"supplier_field": "gics_sector",          "target_table": "companies",          "target_column": "sector",             "data_type": "VARCHAR"},
        {"supplier_field": "gics_sub_industry",    "target_table": "companies",          "target_column": "sub_sector",         "data_type": "VARCHAR"},
        {"supplier_field": "country",              "target_table": "companies",          "target_column": "country",            "data_type": "VARCHAR"},
        {"supplier_field": "year",                 "target_table": "income_statement",   "target_column": "fiscal_year",        "data_type": "INT"},
        {"supplier_field": "revenue_m_usd",        "target_table": "income_statement",   "target_column": "revenue",            "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "cogs_m_usd",           "target_table": "income_statement",   "target_column": "cost_of_goods_sold", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "gross_profit_m_usd",   "target_table": "income_statement",   "target_column": "gross_profit",       "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "operating_income_m_usd","target_table": "income_statement",  "target_column": "operating_income",   "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "ebitda_m_usd",         "target_table": "income_statement",   "target_column": "ebitda",             "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "net_income_m_usd",     "target_table": "income_statement",   "target_column": "net_income",         "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "eps_basic",            "target_table": "income_statement",   "target_column": "eps_basic",          "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "eps_diluted",          "target_table": "income_statement",   "target_column": "eps_diluted",        "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "total_assets_m_usd",   "target_table": "balance_sheet",      "target_column": "total_assets",       "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "current_assets_m_usd", "target_table": "balance_sheet",      "target_column": "current_assets",     "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "cash_m_usd",           "target_table": "balance_sheet",      "target_column": "cash_and_equivalents","data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "total_liabilities_m_usd","target_table": "balance_sheet",    "target_column": "total_liabilities",  "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "longterm_debt_m_usd",  "target_table": "balance_sheet",      "target_column": "long_term_debt",     "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "equity_m_usd",         "target_table": "balance_sheet",      "target_column": "total_equity",       "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "operating_cf_m_usd",   "target_table": "cash_flow_statement","target_column": "operating_cash_flow","data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "capex_m_usd",          "target_table": "cash_flow_statement","target_column": "capital_expenditures","data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "market_cap_b_usd",     "target_table": "company_metrics",    "target_column": "market_cap",         "data_type": "DECIMAL", "unit_multiplier": 1000},
        {"supplier_field": "esg_score",            "target_table": "company_metrics",    "target_column": "esg_score",          "data_type": "DECIMAL", "unit_multiplier": 1},
    ],
    "emerging_edge": [
        {"supplier_field": "company_name",             "target_table": "companies",       "target_column": "company_name",      "data_type": "VARCHAR"},
        {"supplier_field": "sector",                   "target_table": "companies",       "target_column": "sector",            "data_type": "VARCHAR"},
        {"supplier_field": "country",                  "target_table": "companies",       "target_column": "country",           "data_type": "VARCHAR"},
        {"supplier_field": "currency",                 "target_table": "companies",       "target_column": "currency",          "data_type": "VARCHAR"},
        {"supplier_field": "reporting_year",           "target_table": "balance_sheet",   "target_column": "fiscal_year",       "data_type": "INT"},
        {"supplier_field": "total_assets",             "target_table": "balance_sheet",   "target_column": "total_assets",      "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "total_non_current_assets", "target_table": "balance_sheet",   "target_column": "non_current_assets","data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "total_current_assets",     "target_table": "balance_sheet",   "target_column": "current_assets",    "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "cash_and_cash_equivalents","target_table": "balance_sheet",   "target_column": "cash_and_equivalents","data_type": "DECIMAL","unit_multiplier": 1},
        {"supplier_field": "inventories",              "target_table": "balance_sheet",   "target_column": "inventory",         "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "trade_receivables",        "target_table": "balance_sheet",   "target_column": "receivables",       "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "total_liabilities",        "target_table": "balance_sheet",   "target_column": "total_liabilities", "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "total_non_current_liabilities","target_table": "balance_sheet","target_column": "non_current_liabilities","data_type": "DECIMAL","unit_multiplier": 1},
        {"supplier_field": "total_current_liabilities","target_table": "balance_sheet",   "target_column": "current_liabilities","data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "long_term_borrowings",     "target_table": "balance_sheet",   "target_column": "long_term_debt",    "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "short_term_borrowings",    "target_table": "balance_sheet",   "target_column": "short_term_debt",   "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "total_equity",             "target_table": "balance_sheet",   "target_column": "total_equity",      "data_type": "DECIMAL", "unit_multiplier": 1},
    ],
    "alpha_reports": [
        {"supplier_field": "ticker",             "target_table": "companies",         "target_column": "ticker",            "data_type": "VARCHAR"},
        {"supplier_field": "companyname",        "target_table": "companies",         "target_column": "company_name",      "data_type": "VARCHAR"},
        {"supplier_field": "index",              "target_table": "companies",         "target_column": "exchange",          "data_type": "VARCHAR"},
        {"supplier_field": "country",            "target_table": "companies",         "target_column": "country",           "data_type": "VARCHAR"},
        {"supplier_field": "reportingyear",      "target_table": "income_statement",  "target_column": "fiscal_year",       "data_type": "INT"},
        {"supplier_field": "revenue_usd_m",      "target_table": "income_statement",  "target_column": "revenue",           "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "grossprofit_usd_m",  "target_table": "income_statement",  "target_column": "gross_profit",      "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "operatingincome_usd_m","target_table": "income_statement","target_column": "operating_income",  "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "netincome_usd_m",    "target_table": "income_statement",  "target_column": "net_income",        "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "ebitda_usd_m",       "target_table": "income_statement",  "target_column": "ebitda",            "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "eps",                "target_table": "income_statement",  "target_column": "eps_basic",         "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "grossmargin_pct",    "target_table": "income_statement",  "target_column": "gross_margin_pct",  "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "netmargin_pct",      "target_table": "income_statement",  "target_column": "net_margin_pct",    "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "roe_pct",            "target_table": "company_metrics",   "target_column": "roe",               "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "roa_pct",            "target_table": "company_metrics",   "target_column": "roa",               "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "pe_ratio",           "target_table": "company_metrics",   "target_column": "pe_ratio",          "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "ev_ebitda",          "target_table": "company_metrics",   "target_column": "ev_ebitda",         "data_type": "DECIMAL", "unit_multiplier": 1},
    ],
    "snapshotdb": [
        # OCR output: spaces → underscores, lowercase
        {"supplier_field": "company_name",       "target_table": "companies",        "target_column": "company_name",      "data_type": "VARCHAR"},
        {"supplier_field": "country",            "target_table": "companies",        "target_column": "country",           "data_type": "VARCHAR"},
        {"supplier_field": "sector",             "target_table": "companies",        "target_column": "sector",            "data_type": "VARCHAR"},
        {"supplier_field": "currency",           "target_table": "companies",        "target_column": "currency",          "data_type": "VARCHAR"},
        {"supplier_field": "year",               "target_table": "income_statement", "target_column": "fiscal_year",       "data_type": "INT"},
        {"supplier_field": "total_revenue",      "target_table": "income_statement", "target_column": "revenue",           "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "net_profit",         "target_table": "income_statement", "target_column": "net_income",        "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "total_assets",       "target_table": "balance_sheet",    "target_column": "total_assets",      "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "total_equity",       "target_table": "balance_sheet",    "target_column": "total_equity",      "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "eps",                "target_table": "income_statement", "target_column": "eps_basic",         "data_type": "DECIMAL", "unit_multiplier": 1},
        {"supplier_field": "market_capitalisation","target_table": "company_metrics","target_column": "market_cap",        "data_type": "DECIMAL", "unit_multiplier": 1},
    ],
}


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> None:
    log.info("=== ESU Seed Rules — START ===")

    # 1. Register validation rules
    log.info("--- Registering validation rules ---")
    for rule_def in VALIDATION_RULES:
        register_validation_rule(
            rule_key=rule_def["rule_key"],
            rule_type=rule_def["type"],
            description=rule_def["description"],
            params=rule_def["params"],
        )

    # 2. Register transformation rules
    log.info("--- Registering transformation rules ---")
    for t_def in TRANSFORMATION_RULES:
        register_transformation(
            key=t_def["key"],
            t_type=t_def["type"],
            description=t_def["description"],
            input_params=t_def["input_params"],
            output_params=t_def["output_params"],
        )

    # 3. Register supplier rule associations via DP API
    log.info("--- Registering supplier rule associations ---")
    for supplier_code, cfg in SUPPLIER_RULES.items():
        try:
            supplier_id = get_or_create_dp_supplier(supplier_code)
            log.info(f"[DP] supplier_id={supplier_id} for {supplier_code}")
            if cfg["rules"]:
                register_supplier_rules(supplier_id, cfg["country"], cfg["rules"])
            else:
                log.info(f"[DP] No rules to register for {supplier_code}")
        except Exception as exc:
            log.error(f"[DP] Error processing {supplier_code}: {exc}")

    # 4. Seed supplier_field_mapping via docker exec (avoids host MySQL auth issues)
    log.info("--- Seeding supplier_field_mapping (via docker exec) ---")
    try:
        import subprocess
        sql_lines = []
        for supplier_code, mappings in FIELD_MAPPINGS.items():
            for m in mappings:
                sf = m["supplier_field"].replace("'", "\\'")
                tt = m["target_table"]
                tc = m["target_column"]
                dt = m["data_type"]
                um = m.get("unit_multiplier", 1)
                sql_lines.append(
                    f"INSERT IGNORE INTO supplier_field_mapping "
                    f"(supplier_code, supplier_field, gold_zone_table, gold_zone_field, data_type, unit_multiplier) "
                    f"VALUES ('{supplier_code}','{sf}','{tt}','{tc}','{dt}',{um});"
                )
        if sql_lines:
            full_sql = "\n".join(sql_lines)
            result = subprocess.run(
                ["docker", "exec", "-i", "esu_mysql", "mysql",
                 "-uroot", "-pesu_root_pass", "esu_data_processor_db"],
                input=full_sql.encode(),
                capture_output=True,
            )
            if result.returncode == 0:
                log.info(f"[DB] Seeded {len(sql_lines)} field mapping rows")
            else:
                log.error(f"[DB] docker exec failed: {result.stderr.decode()}")
    except Exception as exc:
        log.error(f"[DB] Field mapping seeding failed: {exc}")

    log.info("=== ESU Seed Rules — DONE ===")


if __name__ == "__main__":
    main()
