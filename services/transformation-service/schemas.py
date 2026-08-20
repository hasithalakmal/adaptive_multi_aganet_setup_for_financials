from pydantic import BaseModel
from typing import Optional, List, Any, Dict
from datetime import datetime


class MethodParamOut(BaseModel):
    id: int
    name: str
    data_type: str

    class Config:
        from_attributes = True


class TransformationInputOut(BaseModel):
    transformation_id: int
    param_id: int
    index_number: int
    is_required: bool
    param: Optional[MethodParamOut] = None

    class Config:
        from_attributes = True


class TransformationOutputOut(BaseModel):
    transformation_id: int
    param_id: int
    index_number: int
    param: Optional[MethodParamOut] = None

    class Config:
        from_attributes = True


class TransformationOut(BaseModel):
    id: int
    transformation_key: str
    descrtiption: Optional[str] = None
    transfomation_file_path: str
    type: str
    created_at: Optional[datetime] = None
    inputs: List[TransformationInputOut] = []
    outputs: List[TransformationOutputOut] = []

    class Config:
        from_attributes = True


class ExecuteTransformationRequest(BaseModel):
    transformation_key: str
    inputs: Dict[str, Any]


class ExecuteTransformationResponse(BaseModel):
    outputs: Dict[str, Any]
