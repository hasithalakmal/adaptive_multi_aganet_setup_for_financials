"""
Dynamically creates supplier-specific tables in esu_data_processor_db.
Pattern: <supplier>_raw_data, _clean_data, _quarantine_data, _error_data
Column types: VARCHAR(1000) unless any value in the column exceeds 500 chars → TEXT
"""
from sqlalchemy import text
from sqlalchemy.engine import Engine
import pandas as pd


def _column_type(df: pd.DataFrame, col: str) -> str:
    max_len = df[col].astype(str).str.len().max()
    # VARCHAR(255) is safe within MySQL's 65535-byte row limit for utf8mb4 (max 4 bytes/char)
    return "TEXT" if max_len > 200 else "VARCHAR(255)"


def _table_exists(engine: Engine, table_name: str) -> bool:
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT COUNT(*) FROM information_schema.tables WHERE table_schema = DATABASE() AND table_name = :name"),
            {"name": table_name},
        )
        return result.scalar() > 0


def _reconcile_columns(engine: Engine, table_name: str, df: pd.DataFrame, data_columns: list) -> None:
    """Add any data columns present in df but missing from an existing table.

    Handles schema drift across batches of the same supplier — e.g. snapshotdb's
    OCR produces a year-suffixed column name per batch, so a table created from one
    year must gain the other years' columns rather than rejecting the INSERT.
    """
    with engine.connect() as conn:
        existing = {
            r[0] for r in conn.execute(
                text("SELECT column_name FROM information_schema.columns "
                     "WHERE table_schema = DATABASE() AND table_name = :t"),
                {"t": table_name},
            )
        }
        for c in data_columns:
            if c not in existing:
                conn.execute(text(
                    f"ALTER TABLE `{table_name}` ADD COLUMN `{c}` {_column_type(df, c)} DEFAULT NULL"
                ))
        conn.commit()


def create_supplier_tables(supplier_name: str, df: pd.DataFrame, engine: Engine) -> dict:
    created = []
    existed = []

    data_columns = list(df.columns)

    # --- <supplier>_raw_data ---
    raw_table = f"{supplier_name}_raw_data"
    col_defs = ",\n  ".join(f"`{c}` {_column_type(df, c)} DEFAULT NULL" for c in data_columns)
    ddl = f"""
        CREATE TABLE IF NOT EXISTS `{raw_table}` (
          `id` INT NOT NULL AUTO_INCREMENT,
          `supplier_batch_id` INT NOT NULL,
          `version_id` INT NOT NULL DEFAULT 1,
          {col_defs},
          `status` ENUM('READY','CLEANED','QUARANTINE','DISCARD') NOT NULL DEFAULT 'READY',
          PRIMARY KEY (`id`)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """
    with engine.connect() as conn:
        conn.execute(text(ddl))
        conn.commit()
    if _table_exists(engine, raw_table):
        existed.append(raw_table)
    else:
        created.append(raw_table)

    # --- <supplier>_clean_data ---
    clean_table = f"{supplier_name}_clean_data"
    col_defs = ",\n  ".join(f"`{c}` {_column_type(df, c)} DEFAULT NULL" for c in data_columns)
    ddl = f"""
        CREATE TABLE IF NOT EXISTS `{clean_table}` (
          `id` INT NOT NULL AUTO_INCREMENT,
          `supplier_batch_id` INT NOT NULL,
          `version_id` INT NOT NULL,
          `raw_data_refferance` INT NOT NULL,
          {col_defs},
          `status` ENUM('READY','PUBLISHED') NOT NULL DEFAULT 'READY',
          PRIMARY KEY (`id`)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """
    with engine.connect() as conn:
        conn.execute(text(ddl))
        conn.commit()
    if _table_exists(engine, clean_table):
        existed.append(clean_table)
    else:
        created.append(clean_table)

    # --- <supplier>_quarantine_data ---
    quarantine_table = f"{supplier_name}_quarantine_data"
    col_defs = ",\n  ".join(f"`{c}` {_column_type(df, c)} DEFAULT NULL" for c in data_columns)
    ddl = f"""
        CREATE TABLE IF NOT EXISTS `{quarantine_table}` (
          `id` INT NOT NULL AUTO_INCREMENT,
          `supplier_batch_id` INT NOT NULL,
          `version_id` INT NOT NULL,
          `raw_data_refferance` INT NOT NULL,
          {col_defs},
          `status` ENUM('PENDING','FIXED','DISCARD','NOT_FIXED','ACCEPTED') NOT NULL DEFAULT 'PENDING',
          `clean_data_refferance` INT DEFAULT NULL,
          `new_quarantine_refferance` INT DEFAULT NULL,
          PRIMARY KEY (`id`)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """
    with engine.connect() as conn:
        conn.execute(text(ddl))
        conn.commit()
    if _table_exists(engine, quarantine_table):
        existed.append(quarantine_table)
    else:
        created.append(quarantine_table)

    # --- <supplier>_error_data (fixed structure) ---
    error_table = f"{supplier_name}_error_data"
    ddl = f"""
        CREATE TABLE IF NOT EXISTS `{error_table}` (
          `id` INT NOT NULL AUTO_INCREMENT,
          `quarantine_record_id` INT NOT NULL,
          `error_note` TEXT NOT NULL,
          `field_name` VARCHAR(255) NOT NULL,
          PRIMARY KEY (`id`)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """
    with engine.connect() as conn:
        conn.execute(text(ddl))
        conn.commit()
    if _table_exists(engine, error_table):
        existed.append(error_table)
    else:
        created.append(error_table)

    # Reconcile data columns on the three data tables in case the table pre-existed
    # from a batch whose columns differ (schema drift, e.g. snapshotdb OCR).
    for tbl in (raw_table, clean_table, quarantine_table):
        _reconcile_columns(engine, tbl, df, data_columns)

    return {"tables_created": created, "tables_already_existed": existed}
