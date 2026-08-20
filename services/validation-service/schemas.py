from pydantic import BaseModel
from typing import Optional, List, Any, Dict
from datetime import datetime


class MethodParamOut(BaseModel):
    id: int
    name: str
    data_type: str

    class Config:
        from_attributes = True


class RuleInputOut(BaseModel):
    rule_id: int
    input_param_id: int
    is_required: bool
    index_number: int
    param: Optional[MethodParamOut] = None

    class Config:
        from_attributes = True


class RuleOut(BaseModel):
    id: int
    rule_key: str
    rule_descrtiption: Optional[str] = None
    rule_file_path: str
    type: str
    created_at: Optional[datetime] = None
    inputs: List[RuleInputOut] = []

    class Config:
        from_attributes = True


class ExecuteRuleRequest(BaseModel):
    rule_key: str
    inputs: Dict[str, Any]


class ExecuteRuleResponse(BaseModel):
    valid: bool
    description: str
