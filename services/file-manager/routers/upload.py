from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from pathlib import Path
from typing import Optional
import shutil

from database import get_db
from models import SupplierBatchInput, SupplierBatch
from schemas import SupplierBatchInputOut
from services.readers.reader_factory import get_reader
from services.loaders.csv_loader import write_csv
from config import settings

router = APIRouter()

ALLOWED_TYPES = {"csv", "xlsx", "xls", "xml", "pdf", "jpeg", "jpg"}


@router.post("/upload", response_model=SupplierBatchInputOut, status_code=201, tags=["upload"])
async def upload_file(
    file: UploadFile = File(...),
    supplier_batch_id: int = Form(...),
    version_id: int = Form(...),
    file_type: str = Form(...),
    notes: Optional[str] = Form(None),
    db: Session = Depends(get_db),
):
    file_type = file_type.lower()
    if file_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=400, detail=f"Unsupported file type: {file_type}")

    batch = db.query(SupplierBatch).filter(SupplierBatch.id == supplier_batch_id).first()
    if not batch:
        raise HTTPException(status_code=404, detail="Supplier batch not found")

    existing = (
        db.query(SupplierBatchInput)
        .filter(
            SupplierBatchInput.supplier_batch_id == supplier_batch_id,
            SupplierBatchInput.version_id == version_id,
        )
        .first()
    )
    if existing:
        raise HTTPException(status_code=409, detail="batch_id + version_id already exists")

    file_bytes = await file.read()

    # Build file store paths
    base_dir = Path(settings.FILE_STORE_PATH) / "inputs" / str(supplier_batch_id) / str(version_id)
    base_dir.mkdir(parents=True, exist_ok=True)

    ext = file_type if file_type != "jpg" else "jpeg"
    original_path = str(base_dir / f"original.{ext}")
    converted_path = str(base_dir / "converted.csv")

    # Save original file
    with open(original_path, "wb") as f:
        f.write(file_bytes)

    # Read → normalize → write CSV
    reader = get_reader(file_type)
    df = reader.read(file_bytes, file.filename or "")
    write_csv(df, converted_path)

    # Persist DB record
    record = SupplierBatchInput(
        supplier_batch_id=supplier_batch_id,
        version_id=version_id,
        input_file_type=file_type,
        input_file_path=original_path,
        output_file_path=converted_path,
        notes=notes,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.get("/download/original/{supplier_batch_id}/{version_id}", tags=["upload"])
def download_original(supplier_batch_id: int, version_id: int, db: Session = Depends(get_db)):
    record = (
        db.query(SupplierBatchInput)
        .filter(
            SupplierBatchInput.supplier_batch_id == supplier_batch_id,
            SupplierBatchInput.version_id == version_id,
        )
        .first()
    )
    if not record or not Path(record.input_file_path).exists():
        raise HTTPException(status_code=404, detail="Original file not found")
    return FileResponse(
        record.input_file_path,
        media_type="application/octet-stream",
        filename=f"original_batch{supplier_batch_id}_v{version_id}.{record.input_file_type}",
    )


@router.get("/download/converted/{supplier_batch_id}/{version_id}", tags=["upload"])
def download_converted(supplier_batch_id: int, version_id: int, db: Session = Depends(get_db)):
    record = (
        db.query(SupplierBatchInput)
        .filter(
            SupplierBatchInput.supplier_batch_id == supplier_batch_id,
            SupplierBatchInput.version_id == version_id,
        )
        .first()
    )
    if not record or not Path(record.output_file_path).exists():
        raise HTTPException(status_code=404, detail="Converted CSV not found")
    return FileResponse(
        record.output_file_path,
        media_type="text/csv",
        filename=f"converted_batch{supplier_batch_id}_v{version_id}.csv",
    )


@router.get("/supplier-batch-inputs", response_model=list[SupplierBatchInputOut], tags=["upload"])
def list_batch_inputs(
    supplier_batch_id: Optional[int] = None,
    version_id: Optional[int] = None,
    db: Session = Depends(get_db),
):
    q = db.query(SupplierBatchInput)
    if supplier_batch_id is not None:
        q = q.filter(SupplierBatchInput.supplier_batch_id == supplier_batch_id)
    if version_id is not None:
        q = q.filter(SupplierBatchInput.version_id == version_id)
    return q.all()


@router.get("/supplier-batch-inputs/{supplier_batch_id}/{version_id}", response_model=SupplierBatchInputOut, tags=["upload"])
def get_batch_input(supplier_batch_id: int, version_id: int, db: Session = Depends(get_db)):
    record = (
        db.query(SupplierBatchInput)
        .filter(
            SupplierBatchInput.supplier_batch_id == supplier_batch_id,
            SupplierBatchInput.version_id == version_id,
        )
        .first()
    )
    if not record:
        raise HTTPException(status_code=404, detail="Batch input not found")
    return record
