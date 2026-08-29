from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from database import get_db
from models import SupplierBatch
from schemas import SupplierBatchCreate, SupplierBatchOut

router = APIRouter()


@router.post("/supplier-batches", response_model=SupplierBatchOut, status_code=201, tags=["batches"])
def create_supplier_batch(body: SupplierBatchCreate, db: Session = Depends(get_db)):
    if db.query(SupplierBatch).filter(
        SupplierBatch.supplier_batch_id == body.supplier_batch_id,
        SupplierBatch.supplier_id == body.supplier_id,
    ).first():
        raise HTTPException(status_code=409, detail=f"Batch '{body.supplier_batch_id}' already exists")
    batch = SupplierBatch(
        supplier_batch_id=body.supplier_batch_id,
        supplier_id=body.supplier_id,
        country=body.country.upper(),
    )
    db.add(batch)
    db.commit()
    db.refresh(batch)
    return batch


@router.get("/supplier-batches", response_model=list[SupplierBatchOut], tags=["batches"])
def list_supplier_batches(supplier_id: Optional[int] = None, db: Session = Depends(get_db)):
    q = db.query(SupplierBatch)
    if supplier_id:
        q = q.filter(SupplierBatch.supplier_id == supplier_id)
    return q.all()
