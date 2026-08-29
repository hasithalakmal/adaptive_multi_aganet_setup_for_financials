#!/usr/bin/env python3
"""
Reset all pipeline data (supplier tables, batches, inputs) for a clean Phase 1 re-run.
Preserves: validation rules, transformation rules, supplier rule associations.
Clears: FM supplier_batch, supplier_batch_input, supplier_batch_output
        DP supplier_batch, all <supplier>_raw_data/_clean_data/_quarantine_data/_error_data
        DP batch_execution_audit
"""
import pymysql
import sys

DB = dict(host="127.0.0.1", port=3306, user="root", password="esu_root_pass")

SUPPLIER_PREFIXES = [
    "quantfeed", "northstar", "eurometrics", "asialink",
    "premium_fundamentals", "emerging_edge", "alpha_reports", "snapshotdb",
]

SUFFIXES = ["_raw_data", "_clean_data", "_quarantine_data", "_error_data"]


def run(db_name: str, sql: str, conn) -> None:
    with conn.cursor() as cur:
        cur.execute(f"USE `{db_name}`")
        cur.execute(sql)
    conn.commit()


def main() -> None:
    conn = pymysql.connect(**DB)
    print("Connected to MySQL.")

    # --- File Manager DB ---
    print("\n[FM] Clearing file manager data ...")
    with conn.cursor() as cur:
        cur.execute("USE esu_file_manager_db")
        cur.execute("SET FOREIGN_KEY_CHECKS=0")
        cur.execute("TRUNCATE TABLE supplier_batch_output")
        cur.execute("TRUNCATE TABLE supplier_batch_input")
        cur.execute("TRUNCATE TABLE supplier_batch")
        cur.execute("TRUNCATE TABLE suppliers")
        cur.execute("SET FOREIGN_KEY_CHECKS=1")
    conn.commit()
    print("  → Done")

    # --- Financial DB ---
    print("\n[FIN] Clearing financial API data ...")
    try:
        with conn.cursor() as cur:
            cur.execute("USE esu_financial_db")
            cur.execute("SHOW TABLES")
            tables = [row[0] for row in cur.fetchall()]
            cur.execute("SET FOREIGN_KEY_CHECKS=0")
            for t in tables:
                cur.execute(f"TRUNCATE TABLE `{t}`")
                print(f"  → Truncated esu_financial_db.{t}")
            cur.execute("SET FOREIGN_KEY_CHECKS=1")
        conn.commit()
    except Exception as e:
        print(f"  → Skip (esu_financial_db not ready or empty): {e}")

    # --- Data Processor DB ---
    print("\n[DP] Clearing data processor data ...")
    with conn.cursor() as cur:
        cur.execute("USE esu_data_processor_db")
        cur.execute("SET FOREIGN_KEY_CHECKS=0")

        # Drop dynamic supplier tables
        for prefix in SUPPLIER_PREFIXES:
            for suffix in SUFFIXES:
                table = f"`{prefix}{suffix}`"
                cur.execute(f"DROP TABLE IF EXISTS {table}")
                print(f"  → Dropped {prefix}{suffix}")

        # Truncate static tables
        for t in ["batch_execution_audit", "supplier_batch", "suppliers"]:
            cur.execute(f"TRUNCATE TABLE `{t}`")
            print(f"  → Truncated {t}")

        cur.execute("SET FOREIGN_KEY_CHECKS=1")
    conn.commit()
    print("  → Done")

    conn.close()
    print("\nReset complete. Rules and rule associations are preserved.")
    print("Re-run: .venv/bin/python scripts/feed_pipeline.py --profile phase1 --sampled")


if __name__ == "__main__":
    main()
