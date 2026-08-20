from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Supplier
from schemas import SupplierCreate, SupplierOut

router = APIRouter()


@router.post("/suppliers", response_model=SupplierOut, status_code=201, tags=["suppliers"])
def create_supplier(body: SupplierCreate, db: Session = Depends(get_db)):
    code = body.supplier_name.strip().lower()
    if db.query(Supplier).filter(Supplier.supplier_code == code).first():
        raise HTTPException(status_code=409, detail=f"Supplier '{code}' already exists")
    supplier = Supplier(supplier_code=code)
    db.add(supplier)
    db.commit()
    db.refresh(supplier)
    return supplier


@router.get("/suppliers", response_model=list[SupplierOut], tags=["suppliers"])
def list_suppliers(db: Session = Depends(get_db)):
    return db.query(Supplier).all()
