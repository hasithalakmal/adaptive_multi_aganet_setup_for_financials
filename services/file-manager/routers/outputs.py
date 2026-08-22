from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from pathlib import Path
import pandas as pd

from database import get_db
from models import SupplierBatchOutput
from schemas import StoreOutputRequest, SupplierBatchOutputOut
from config import settings

router = APIRouter()


@router.post("/store-output", response_model=SupplierBatchOutputOut, status_code=201, tags=["outputs"])
def store_output(body: StoreOutputRequest, db: Session = Depends(get_db)):
    base_dir = (
        Path(settings.FILE_STORE_PATH) / "outputs" / str(body.supplier_batch_id) / str(body.version_id)
    )
    base_dir.mkdir(parents=True, exist_ok=True)

    clean_path = str(base_dir / "clean_data.csv")
    quarantine_path = str(base_dir / "quarantine_data.csv")

    # Write clean CSV
    clean_df = pd.DataFrame(body.clean_records) if body.clean_records else pd.DataFrame()
    clean_df.to_csv(clean_path, index=False)

    # Write quarantine CSV — add discard and bypass columns
    quarantine_df = pd.DataFrame(body.quarantine_records) if body.quarantine_records else pd.DataFrame()
    if not quarantine_df.empty:
        quarantine_df["discard"] = False
        quarantine_df["bypass"] = False
    quarantine_df.to_csv(quarantine_path, index=False)

    # Upsert supplier_batch_output record
    existing = (
        db.query(SupplierBatchOutput)
        .filter(
            SupplierBatchOutput.supplier_batch_id == body.supplier_batch_id,
            SupplierBatchOutput.version_id == body.version_id,
        )
        .first()
    )
    if existing:
        existing.clean_file_path = clean_path
        existing.qurantine_file_path = quarantine_path
        db.commit()
        db.refresh(existing)
        return existing

    record = SupplierBatchOutput(
        supplier_batch_id=body.supplier_batch_id,
        version_id=body.version_id,
        clean_file_path=clean_path,
        qurantine_file_path=quarantine_path,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.get("/supplier-batch-outputs", response_model=list[SupplierBatchOutputOut], tags=["outputs"])
def list_batch_outputs(supplier_batch_id: int, db: Session = Depends(get_db)):
    return (
        db.query(SupplierBatchOutput)
        .filter(SupplierBatchOutput.supplier_batch_id == supplier_batch_id)
        .order_by(SupplierBatchOutput.version_id)
        .all()
    )


@router.get("/supplier-batch-outputs/{supplier_batch_id}/{version_id}", response_model=SupplierBatchOutputOut, tags=["outputs"])
def get_batch_output(supplier_batch_id: int, version_id: int, db: Session = Depends(get_db)):
    record = (
        db.query(SupplierBatchOutput)
        .filter(
            SupplierBatchOutput.supplier_batch_id == supplier_batch_id,
            SupplierBatchOutput.version_id == version_id,
        )
        .first()
    )
    if not record:
        raise HTTPException(status_code=404, detail="Output not found")
    return record


@router.get("/download/clean/{supplier_batch_id}/{version_id}", tags=["outputs"])
def download_clean(supplier_batch_id: int, version_id: int, db: Session = Depends(get_db)):
    record = (
        db.query(SupplierBatchOutput)
        .filter(
            SupplierBatchOutput.supplier_batch_id == supplier_batch_id,
            SupplierBatchOutput.version_id == version_id,
        )
        .first()
    )
    if not record or not Path(record.clean_file_path).exists():
        raise HTTPException(status_code=404, detail="Clean file not found")
    return FileResponse(
        record.clean_file_path,
        media_type="text/csv",
        filename=f"clean_data_batch{supplier_batch_id}_v{version_id}.csv",
    )


@router.get("/download/quarantine/{supplier_batch_id}/{version_id}", tags=["outputs"])
def download_quarantine(supplier_batch_id: int, version_id: int, db: Session = Depends(get_db)):
    record = (
        db.query(SupplierBatchOutput)
        .filter(
            SupplierBatchOutput.supplier_batch_id == supplier_batch_id,
            SupplierBatchOutput.version_id == version_id,
        )
        .first()
    )
    if not record or not Path(record.qurantine_file_path).exists():
        raise HTTPException(status_code=404, detail="Quarantine file not found")
    return FileResponse(
        record.qurantine_file_path,
        media_type="text/csv",
        filename=f"quarantine_data_batch{supplier_batch_id}_v{version_id}.csv",
    )
