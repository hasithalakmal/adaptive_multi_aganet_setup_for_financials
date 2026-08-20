from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from database import get_db
from models import SupplierBatch, Supplier
from schemas import SupplierBatchCreate, SupplierBatchOut

router = APIRouter()


@router.post("/supplier-batches", response_model=SupplierBatchOut, status_code=201, tags=["batches"])
def create_supplier_batch(body: SupplierBatchCreate, db: Session = Depends(get_db)):
    if db.query(SupplierBatch).filter(SupplierBatch.supplier_batch_id == body.supplier_batch_id).first():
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


@router.get("/supplier-batches/{batch_id}", response_model=SupplierBatchOut, tags=["batches"])
def get_supplier_batch(batch_id: int, db: Session = Depends(get_db)):
    batch = db.query(SupplierBatch).filter(SupplierBatch.id == batch_id).first()
    if not batch:
        raise HTTPException(status_code=404, detail="Batch not found")
    return batch
