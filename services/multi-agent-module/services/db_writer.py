"""
DBWriter — persists AI ingestion results to esu_data_processor_db.
Writes: supplier_rule_association, supplier_rule_params, supplier_field_mapping, ai_execution_log.
"""
import pymysql
from config import settings


def _normalize_rule_type(value) -> str:
    """Coerce model-provided rule type to the DB enum ('VALIDATE','TRANSFORM')."""
    v = str(value or "").strip().upper()
    if v.startswith("TRANSFORM"):
        return "TRANSFORM"
    return "VALIDATE"


def _get_conn():
    return pymysql.connect(
        host=settings.DB_HOST,
        port=settings.DB_PORT,
        user=settings.DB_USER,
        password=settings.DB_PASSWORD,
        database="esu_data_processor_db",
        autocommit=False,
    )


def get_or_create_supplier_id(supplier_code: str) -> int:
    conn = _get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id FROM suppliers WHERE supplier_code = %s", (supplier_code.lower(),))
            row = cur.fetchone()
            if row:
                return row[0]
        with conn.cursor() as cur:
            cur.execute("INSERT IGNORE INTO suppliers (supplier_code) VALUES (%s)", (supplier_code.lower(),))
        conn.commit()
        with conn.cursor() as cur:
            cur.execute("SELECT id FROM suppliers WHERE supplier_code = %s", (supplier_code.lower(),))
            return cur.fetchone()[0]
    finally:
        conn.close()


def save_rule_associations(supplier_code: str, country: str, rule_mappings: list) -> int:
    """Insert rule associations for this supplier. Returns count inserted."""
    if not rule_mappings:
        return 0
    supplier_id = get_or_create_supplier_id(supplier_code)
    conn = _get_conn()
    count = 0
    try:
        with conn.cursor() as cur:
            # Delete child params first (FK: supplier_rule_params.rule_association_id)
            cur.execute(
                """DELETE p FROM supplier_rule_params p
                   JOIN supplier_rule_association a ON p.rule_association_id = a.id
                   WHERE a.supplier_id = %s AND a.country = %s""",
                (supplier_id, country),
            )
            cur.execute(
                "DELETE FROM supplier_rule_association WHERE supplier_id = %s AND country = %s",
                (supplier_id, country),
            )
            for m in rule_mappings:
                if not isinstance(m, dict):
                    continue
                rule_type = _normalize_rule_type(m.get("type"))
                key_name = m.get("rule_key", "")
                index_number = m.get("index", count + 1)
                input_fields = m.get("input_fields", []) or []
                output_fields = m.get("output_fields", []) or []
                if not isinstance(input_fields, list):
                    input_fields = [input_fields]
                if not isinstance(output_fields, list):
                    output_fields = [output_fields]
                if not key_name:
                    continue
                cur.execute(
                    """INSERT INTO supplier_rule_association
                       (supplier_id, country, type, key_name, index_number, is_active)
                       VALUES (%s, %s, %s, %s, %s, 1)""",
                    (supplier_id, country, rule_type, key_name, index_number),
                )
                assoc_id = cur.lastrowid
                for idx, field in enumerate(input_fields):
                    cur.execute(
                        "INSERT INTO supplier_rule_params (rule_association_id, type, field_name, index_number) "
                        "VALUES (%s, 'INPUT', %s, %s)",
                        (assoc_id, field, idx),
                    )
                for idx, field in enumerate(output_fields):
                    cur.execute(
                        "INSERT INTO supplier_rule_params (rule_association_id, type, field_name, index_number) "
                        "VALUES (%s, 'OUTPUT', %s, %s)",
                        (assoc_id, field, idx),
                    )
                count += 1
        conn.commit()
    finally:
        conn.close()
    return count


def save_field_mappings(supplier_code: str, mappings: list) -> int:
    """Insert field mappings for this supplier. Returns count inserted."""
    if not mappings:
        return 0
    conn = _get_conn()
    count = 0
    try:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM supplier_field_mapping WHERE supplier_code = %s",
                (supplier_code.lower(),),
            )
            seen_fields = set()
            for m in mappings:
                if not isinstance(m, dict):
                    continue
                supplier_field = m.get("supplier_field", "")
                gold_zone_table = m.get("gold_zone_table", "")
                gold_zone_field = m.get("gold_zone_field", "")
                data_type = m.get("data_type", "DECIMAL")
                unit_multiplier = m.get("unit_multiplier", 1)
                if not supplier_field or not gold_zone_table or not gold_zone_field:
                    continue
                # Unique key is (supplier_code, supplier_field): a field can map to only
                # one gold target. Stronger models map e.g. fiscal_year to several tables;
                # keep the first and skip the rest to avoid duplicate-key failures.
                if supplier_field in seen_fields:
                    continue
                seen_fields.add(supplier_field)
                cur.execute(
                    """INSERT INTO supplier_field_mapping
                       (supplier_code, supplier_field, gold_zone_table, gold_zone_field, data_type, unit_multiplier)
                       VALUES (%s, %s, %s, %s, %s, %s)""",
                    (
                        supplier_code.lower(),
                        supplier_field,
                        gold_zone_table,
                        gold_zone_field,
                        data_type,
                        unit_multiplier,
                    ),
                )
                count += 1
        conn.commit()
    finally:
        conn.close()
    return count


def log_ai_execution(
    supplier_code: str,
    supplier_batch_id: int,
    ai_model: str,
    communication_pattern: str,
    agent_name: str,
    tokens_in: int,
    tokens_out: int,
    cost_usd: float,
    duration_ms: int,
    rules_mapped: int = 0,
    rules_created: int = 0,
    field_mappings_created: int = 0,
    status: str = "SUCCESS",
    error_message: str = None,
) -> None:
    conn = _get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """INSERT INTO ai_execution_log
                   (supplier_code, supplier_batch_id, ai_model, communication_pattern,
                    agent_name, tokens_in, tokens_out, estimated_cost_usd, duration_ms,
                    rules_mapped, rules_created, field_mappings_created, status, error_message)
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                (
                    supplier_code.lower(),
                    supplier_batch_id,
                    ai_model,
                    communication_pattern,
                    agent_name,
                    tokens_in,
                    tokens_out,
                    cost_usd,
                    duration_ms,
                    rules_mapped,
                    rules_created,
                    field_mappings_created,
                    status,
                    error_message,
                ),
            )
        conn.commit()
    except Exception:
        pass
    finally:
        conn.close()
