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


class RuleParamRequest(BaseModel):
    type: str  # INPUT | OUTPUT
    field_name: str
    index_number: int


class RuleAssociationItemRequest(BaseModel):
    type: str  # TRANSFORM | VALIDATE
    key_name: str
    index_number: int
    is_active: bool = True
    params: List[RuleParamRequest]


class CreateSupplierRulesRequest(BaseModel):
    supplier_id: int
    country: str
    rules: List[RuleAssociationItemRequest]


class SupplierRuleParamOut(BaseModel):
    id: int
    rule_association_id: int
    type: str
    field_name: str
    index_number: int

    class Config:
        from_attributes = True


class SupplierRuleAssociationOut(BaseModel):
    id: int
    supplier_id: int
    country: str
    type: str
    key_name: str
    index_number: int
    is_active: bool
    created_at: Optional[datetime] = None
    params: List[SupplierRuleParamOut] = []

    class Config:
        from_attributes = True


class ProcessRequest(BaseModel):
    supplier_batch_id: int
    version_id: int
    profile_name: Optional[str] = None
    fm_batch_id: Optional[int] = None  # FM batch ID if it differs from DP batch ID


class ProcessCorrectionRequest(BaseModel):
    supplier_batch_id: int
    version_id: int


class CreateTablesRequest(BaseModel):
    supplier_name: str
    csv_file_path: str


class ErrorBreakdownItem(BaseModel):
    field_name: str
    error_count: int
    percentage: float


class ProcessResult(BaseModel):
    supplier_batch_id: int
    version_id: int
    total_records: int
    cleaned_count: int
    quarantine_count: int
    cleaned_percentage: float
    quarantine_percentage: float
    error_breakdown: List[ErrorBreakdownItem] = []


class CorrectionResult(BaseModel):
    supplier_batch_id: int
    version_id: int
    total_processed: int
    discarded: int
    bypassed: int
    newly_cleaned: int
    still_quarantine: int


class PaginatedResponse(BaseModel):
    total: int
    page: int
    page_size: int
    records: List[Dict[str, Any]]


class PublishRequest(BaseModel):
    supplier_batch_id: int
    profile_name: str = "default"


class PublishResult(BaseModel):
    supplier_batch_id: int
    records_published: int
    status: str
