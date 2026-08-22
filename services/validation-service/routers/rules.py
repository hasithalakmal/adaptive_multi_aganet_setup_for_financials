import json
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session

from database import get_db
from models import Rule, MethodParam, RuleInput
from schemas import RuleOut, ExecuteRuleRequest, ExecuteRuleResponse
from services.rule_executor import execute_rule
from config import settings

router = APIRouter()


def _build_rule_out(rule: Rule, db: Session) -> RuleOut:
    from schemas import RuleInputOut, MethodParamOut
    inputs_raw = (
        db.query(RuleInput, MethodParam)
        .join(MethodParam, RuleInput.input_param_id == MethodParam.id)
        .filter(RuleInput.rule_id == rule.id)
        .order_by(RuleInput.index_number)
        .all()
    )
    inputs = []
    for ri, mp in inputs_raw:
        inputs.append(
            RuleInputOut(
                rule_id=ri.rule_id,
                input_param_id=ri.input_param_id,
                is_required=bool(ri.is_required),
                index_number=ri.index_number,
                param=MethodParamOut(id=mp.id, name=mp.name, data_type=mp.data_type),
            )
        )
    return RuleOut(
        id=rule.id,
        rule_key=rule.rule_key,
        rule_descrtiption=rule.rule_descrtiption,
        rule_file_path=rule.rule_file_path,
        type=rule.type,
        created_at=rule.created_at,
        inputs=inputs,
    )


@router.post("/rules", response_model=RuleOut, status_code=201, tags=["rules"])
async def create_rule(
    rule_key: str = Form(...),
    rule_description: Optional[str] = Form(None),
    type: str = Form(...),
    params: str = Form(...),  # JSON array
    python_file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    if db.query(Rule).filter(Rule.rule_key == rule_key).first():
        raise HTTPException(status_code=409, detail=f"Rule key '{rule_key}' already exists")

    params_list = json.loads(params)

    # Type constraints
    if type == "SINGLE_FIELD" and len(params_list) != 1:
        raise HTTPException(status_code=400, detail="SINGLE_FIELD rules must have exactly 1 input param")
    if type == "MULTI_RAW":
        if len(params_list) != 1:
            raise HTTPException(status_code=400, detail="MULTI_RAW rules must have exactly 1 input param")
        if params_list[0].get("data_type") != "DATA_FRAME":
            raise HTTPException(status_code=400, detail="MULTI_RAW param data_type must be DATA_FRAME")

    # Save python file
    script_dir = Path(settings.RULE_SCRIPTS_PATH)
    script_dir.mkdir(parents=True, exist_ok=True)
    file_path = script_dir / f"{rule_key}.py"
    content = await python_file.read()
    file_path.write_bytes(content)

    # Insert rule
    rule = Rule(
        rule_key=rule_key,
        rule_descrtiption=rule_description,
        rule_file_path=str(file_path),
        type=type,
    )
    db.add(rule)
    db.flush()

    # Insert params
    for p in params_list:
        param = MethodParam(name=p["name"], data_type=p["data_type"])
        db.add(param)
        db.flush()
        ri = RuleInput(
            rule_id=rule.id,
            input_param_id=param.id,
            is_required=int(p.get("is_required", True)),
            index_number=p.get("index_number", 0),
        )
        db.add(ri)

    db.commit()
    db.refresh(rule)
    return _build_rule_out(rule, db)


@router.get("/rules", response_model=list[RuleOut], tags=["rules"])
def list_rules(type: Optional[str] = None, db: Session = Depends(get_db)):
    q = db.query(Rule)
    if type:
        q = q.filter(Rule.type == type)
    return [_build_rule_out(r, db) for r in q.all()]


@router.get("/rules/{rule_key}/script", tags=["rules"])
def get_rule_script(rule_key: str, db: Session = Depends(get_db)):
    rule = db.query(Rule).filter(Rule.rule_key == rule_key).first()
    if not rule:
        raise HTTPException(status_code=404, detail="Rule not found")
    path = Path(rule.rule_file_path)
    if not path.exists():
        raise HTTPException(status_code=404, detail=f"Script file not found at {rule.rule_file_path}")
    return {"rule_key": rule_key, "content": path.read_text()}


@router.get("/rules/{rule_key}", response_model=RuleOut, tags=["rules"])
def get_rule(rule_key: str, db: Session = Depends(get_db)):
    rule = db.query(Rule).filter(Rule.rule_key == rule_key).first()
    if not rule:
        raise HTTPException(status_code=404, detail="Rule not found")
    return _build_rule_out(rule, db)


@router.delete("/rules/by-id/{rule_id}", status_code=204, tags=["rules"])
def delete_rule(rule_id: int, db: Session = Depends(get_db)):
    rule = db.query(Rule).filter(Rule.id == rule_id).first()
    if not rule:
        raise HTTPException(status_code=404, detail="Rule not found")
    db.query(RuleInput).filter(RuleInput.rule_id == rule_id).delete()
    db.delete(rule)
    db.commit()


@router.post("/execute", response_model=ExecuteRuleResponse, tags=["execute"])
def execute(body: ExecuteRuleRequest, db: Session = Depends(get_db)):
    rule = db.query(Rule).filter(Rule.rule_key == body.rule_key).first()
    if not rule:
        raise HTTPException(status_code=404, detail=f"Rule '{body.rule_key}' not found")
    return execute_rule(body.rule_key, body.inputs, db)
