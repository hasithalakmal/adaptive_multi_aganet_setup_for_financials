#!/usr/bin/env python3
"""
Reset all pipeline data for a clean Phase 2 re-run.

What is CLEARED:
  - FM:  supplier_batch_output, supplier_batch_input, supplier_batch, suppliers
  - DP:  all <supplier>_raw/clean/quarantine/error_data tables (dynamic discovery)
         batch_execution_audit, supplier_batch, suppliers, ai_execution_log
         supplier_field_mapping, supplier_rule_association, supplier_rule_params
  - FA:  all tables in esu_financial_db

What is PRESERVED:
  - Validation rules (esu_validation_db)
  - Transformation rules (esu_transformation_db)
  - supplier_ground_truth — static dataset metadata

Usage:
    python scripts/reset_pipeline_data.py
    python scripts/reset_pipeline_data.py --preserve-rules   # keep rule associations
    python scripts/reset_pipeline_data.py --dry-run
"""
import argparse
import pymysql

DB_ROOT = dict(host="127.0.0.1", port=3307, user="root", password="esu_root_pass")

DATA_TABLE_SUFFIXES = ["_raw_data", "_clean_data", "_quarantine_data", "_error_data"]


def _discover_dynamic_tables(conn) -> list:
    with conn.cursor() as cur:
        cur.execute("USE esu_data_processor_db")
        cur.execute("SHOW TABLES")
        all_tables = [row[0] for row in cur.fetchall()]
    return [t for t in all_tables if any(t.endswith(s) for s in DATA_TABLE_SUFFIXES)]


def run(dry_run: bool, preserve_rules: bool) -> None:
    conn = pymysql.connect(**DB_ROOT)
    print("Connected to MySQL (root).")

    # ── File Manager DB ──────────────────────────────────────────────────────
    print("\n[FM] Clearing file manager data...")
    with conn.cursor() as cur:
        cur.execute("USE esu_file_manager_db")
        cur.execute("SET FOREIGN_KEY_CHECKS=0")
        for t in ["supplier_batch_output", "supplier_batch_input", "supplier_batch", "suppliers"]:
            if dry_run:
                print(f"  [DRY] TRUNCATE esu_file_manager_db.{t}")
            else:
                cur.execute(f"TRUNCATE TABLE `{t}`")
                print(f"  → Truncated {t}")
        cur.execute("SET FOREIGN_KEY_CHECKS=1")
    if not dry_run:
        conn.commit()

    # ── Financial DB ─────────────────────────────────────────────────────────
    print("\n[FA] Clearing financial API data...")
    try:
        with conn.cursor() as cur:
            cur.execute("USE esu_financial_db")
            cur.execute("SHOW TABLES")
            fa_tables = [row[0] for row in cur.fetchall()]
            cur.execute("SET FOREIGN_KEY_CHECKS=0")
            for t in fa_tables:
                if dry_run:
                    print(f"  [DRY] TRUNCATE esu_financial_db.{t}")
                else:
                    cur.execute(f"TRUNCATE TABLE `{t}`")
                    print(f"  → Truncated {t}")
            cur.execute("SET FOREIGN_KEY_CHECKS=1")
        if not dry_run:
            conn.commit()
    except Exception as e:
        print(f"  → Skip (esu_financial_db): {e}")

    # ── Data Processor DB ────────────────────────────────────────────────────
    print("\n[DP] Clearing data processor data...")
    dynamic_tables = _discover_dynamic_tables(conn)
    print(f"  Found {len(dynamic_tables)} dynamic supplier tables to drop")

    with conn.cursor() as cur:
        cur.execute("USE esu_data_processor_db")
        cur.execute("SET FOREIGN_KEY_CHECKS=0")

        for t in dynamic_tables:
            if dry_run:
                print(f"  [DRY] DROP TABLE {t}")
            else:
                cur.execute(f"DROP TABLE IF EXISTS `{t}`")
                print(f"  → Dropped {t}")

        static_tables = ["ai_execution_log", "batch_execution_audit", "supplier_batch", "suppliers"]
        if not preserve_rules:
            static_tables += ["supplier_rule_params", "supplier_rule_association", "supplier_field_mapping"]

        for t in static_tables:
            if dry_run:
                print(f"  [DRY] TRUNCATE {t}")
            else:
                cur.execute(f"TRUNCATE TABLE `{t}`")
                print(f"  → Truncated {t}")

        cur.execute("SET FOREIGN_KEY_CHECKS=1")

    if not dry_run:
        conn.commit()

    conn.close()

    if dry_run:
        print("\n[DRY RUN] No changes made.")
    else:
        print("\nReset complete.")
        print("  Preserved: validation rules, transformation rules, supplier_ground_truth")
        if preserve_rules:
            print("  Preserved: rule associations and field mappings")
        print("\nNext steps:")
        print("  python scripts/phase2_run.py --phase ai --test      # AI ingestion with sampled data")
        print("  python scripts/phase2_run.py --phase data --test    # Data processing")
        print("  python scripts/phase2_run.py --phase all            # Full run with generated data")


def main() -> None:
    parser = argparse.ArgumentParser(description="Reset pipeline data for a clean run")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be deleted without deleting")
    parser.add_argument("--preserve-rules", action="store_true",
                        help="Keep rule associations, rule params, and field mappings")
    args = parser.parse_args()
    run(dry_run=args.dry_run, preserve_rules=args.preserve_rules)


if __name__ == "__main__":
    main()
