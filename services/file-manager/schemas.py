from pydantic import BaseModel
from typing import Optional, List, Any, Dict
from datetime import datetime


class SupplierCreate(BaseModel):
    supplier_name: str


class SupplierOut(BaseModel):
    id: int
    supplier_code: str

    class Config:
        from_attributes = True


class SupplierBatchCreate(BaseModel):
    supplier_batch_id: str
    supplier_id: int
    country: str


class SupplierBatchOut(BaseModel):
    id: int
    supplier_batch_id: str
    supplier_id: int
    country: str
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class SupplierBatchInputOut(BaseModel):
    id: int
    supplier_batch_id: int
    version_id: int
    input_file_type: str
    input_file_path: str
    output_file_path: str
    notes: Optional[str] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class StoreOutputRequest(BaseModel):
    supplier_batch_id: int
    version_id: int
    clean_records: List[Dict[str, Any]]
    quarantine_records: List[Dict[str, Any]]


class SupplierBatchOutputOut(BaseModel):
    id: int
    supplier_batch_id: int
    version_id: int
    clean_file_path: str
    qurantine_file_path: str
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
