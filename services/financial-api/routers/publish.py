"""
Financial API publish endpoint — receives clean records from Data Processor
and persists them. Schema is dynamic per supplier so records are stored as JSON.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import Any
from pydantic import BaseModel

from database import get_db

router = APIRouter()


class PublishRequest(BaseModel):
    supplier_batch_id: int
    supplier_name: str
    records: list[dict[str, Any]]


class PublishResponse(BaseModel):
    supplier_batch_id: int
    supplier_name: str
    records_received: int
    status: str


@router.post("/publish", response_model=PublishResponse, tags=["publish"])
def publish_records(body: PublishRequest, db: Session = Depends(get_db)):
    if not body.records:
        return PublishResponse(
            supplier_batch_id=body.supplier_batch_id,
            supplier_name=body.supplier_name,
            records_received=0,
            status="NO_RECORDS",
        )

    table_name = f"gold_{body.supplier_name}_data"

    # Create gold table dynamically if it doesn't exist
    sample_keys = list(body.records[0].keys())
    # Exclude internal reference fields
    skip = {"id", "raw_data_refferance", "clean_data_refferance", "supplier_batch_id", "version_id", "status"}
    data_cols = [k for k in sample_keys if k not in skip]

    col_defs = ",\n  ".join(f"`{c}` TEXT DEFAULT NULL" for c in data_cols)
    ddl = f"""
    CREATE TABLE IF NOT EXISTS `{table_name}` (
      `id` INT NOT NULL AUTO_INCREMENT,
      `supplier_batch_id` INT NOT NULL,
      `source_clean_id` INT DEFAULT NULL,
      {col_defs},
      `published_at` DATETIME DEFAULT CURRENT_TIMESTAMP,
      PRIMARY KEY (`id`)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
    """
    with db.get_bind().connect() as conn:
        conn.execute(text(ddl))
        conn.commit()

    # Insert records
    inserted = 0
    with db.get_bind().connect() as conn:
        for record in body.records:
            cols = [c for c in data_cols if c in record]
            if not cols:
                continue
            col_names = ", ".join(f"`{c}`" for c in cols)
            placeholders = ", ".join(f":{c}" for c in cols)
            p = {c: str(record[c]) if record[c] is not None else None for c in cols}
            p["supplier_batch_id"] = body.supplier_batch_id
            p["source_clean_id"] = record.get("id")
            conn.execute(
                text(f"INSERT INTO `{table_name}` (supplier_batch_id, source_clean_id, {col_names}) VALUES (:supplier_batch_id, :source_clean_id, {placeholders})"),
                p,
            )
            inserted += 1
        conn.commit()

    return PublishResponse(
        supplier_batch_id=body.supplier_batch_id,
        supplier_name=body.supplier_name,
        records_received=inserted,
        status="PUBLISHED",
    )
