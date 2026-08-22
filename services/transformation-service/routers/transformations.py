import json
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session

from database import get_db
from models import Transformation, MethodParam, TransformationInput, TransformationOutput
from schemas import TransformationOut, ExecuteTransformationRequest, ExecuteTransformationResponse
from services.transformation_executor import execute_transformation
from config import settings

router = APIRouter()


def _build_out(t: Transformation, db: Session) -> TransformationOut:
    from schemas import TransformationInputOut, TransformationOutputOut, MethodParamOut

    input_rows = (
        db.query(TransformationInput, MethodParam)
        .join(MethodParam, TransformationInput.param_id == MethodParam.id)
        .filter(TransformationInput.transformation_id == t.id)
        .order_by(TransformationInput.index_number)
        .all()
    )
    output_rows = (
        db.query(TransformationOutput, MethodParam)
        .join(MethodParam, TransformationOutput.param_id == MethodParam.id)
        .filter(TransformationOutput.transformation_id == t.id)
        .order_by(TransformationOutput.index_number)
        .all()
    )

    inputs = [
        TransformationInputOut(
            transformation_id=ti.transformation_id,
            param_id=ti.param_id,
            index_number=ti.index_number,
            is_required=bool(ti.is_required),
            param=MethodParamOut(id=mp.id, name=mp.name, data_type=mp.data_type),
        )
        for ti, mp in input_rows
    ]
    outputs = [
        TransformationOutputOut(
            transformation_id=to_.transformation_id,
            param_id=to_.param_id,
            index_number=to_.index_number,
            param=MethodParamOut(id=mp.id, name=mp.name, data_type=mp.data_type),
        )
        for to_, mp in output_rows
    ]
    return TransformationOut(
        id=t.id,
        transformation_key=t.transformation_key,
        descrtiption=t.descrtiption,
        transfomation_file_path=t.transfomation_file_path,
        type=t.type,
        created_at=t.created_at,
        inputs=inputs,
        outputs=outputs,
    )


@router.post("/transformations", response_model=TransformationOut, status_code=201, tags=["transformations"])
async def create_transformation(
    transformation_key: str = Form(...),
    description: Optional[str] = Form(None),
    type: str = Form(...),
    input_params: str = Form(...),   # JSON array
    output_params: str = Form("[]"), # JSON array
    python_file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    if db.query(Transformation).filter(Transformation.transformation_key == transformation_key).first():
        raise HTTPException(status_code=409, detail=f"Transformation key '{transformation_key}' already exists")

    inputs_list = json.loads(input_params)
    outputs_list = json.loads(output_params)

    if type == "SINGLE_FIELD" and len(inputs_list) != 1:
        raise HTTPException(status_code=400, detail="SINGLE_FIELD transformations must have exactly 1 input param")

    script_dir = Path(settings.TRANSFORM_SCRIPTS_PATH)
    script_dir.mkdir(parents=True, exist_ok=True)
    file_path = script_dir / f"{transformation_key}.py"
    content = await python_file.read()
    file_path.write_bytes(content)

    t = Transformation(
        transformation_key=transformation_key,
        descrtiption=description,
        transfomation_file_path=str(file_path),
        type=type,
    )
    db.add(t)
    db.flush()

    for p in inputs_list:
        param = MethodParam(name=p["name"], data_type=p["data_type"])
        db.add(param)
        db.flush()
        ti = TransformationInput(
            transformation_id=t.id,
            param_id=param.id,
            index_number=p.get("index_number", 0),
            is_required=int(p.get("is_required", True)),
        )
        db.add(ti)

    for p in outputs_list:
        param = MethodParam(name=p["name"], data_type=p["data_type"])
        db.add(param)
        db.flush()
        to_ = TransformationOutput(
            transformation_id=t.id,
            param_id=param.id,
            index_number=p.get("index_number", 0),
        )
        db.add(to_)

    db.commit()
    db.refresh(t)
    return _build_out(t, db)


@router.get("/transformations", response_model=list[TransformationOut], tags=["transformations"])
def list_transformations(type: Optional[str] = None, db: Session = Depends(get_db)):
    q = db.query(Transformation)
    if type:
        q = q.filter(Transformation.type == type)
    return [_build_out(t, db) for t in q.all()]


@router.get("/transformations/{transformation_key}/script", tags=["transformations"])
def get_transformation_script(transformation_key: str, db: Session = Depends(get_db)):
    t = db.query(Transformation).filter(Transformation.transformation_key == transformation_key).first()
    if not t:
        raise HTTPException(status_code=404, detail="Transformation not found")
    path = Path(t.transfomation_file_path)
    if not path.exists():
        raise HTTPException(status_code=404, detail=f"Script file not found at {t.transfomation_file_path}")
    return {"transformation_key": transformation_key, "content": path.read_text()}


@router.get("/transformations/{transformation_key}", response_model=TransformationOut, tags=["transformations"])
def get_transformation(transformation_key: str, db: Session = Depends(get_db)):
    t = db.query(Transformation).filter(Transformation.transformation_key == transformation_key).first()
    if not t:
        raise HTTPException(status_code=404, detail="Transformation not found")
    return _build_out(t, db)


@router.delete("/transformations/by-id/{transformation_id}", status_code=204, tags=["transformations"])
def delete_transformation(transformation_id: int, db: Session = Depends(get_db)):
    t = db.query(Transformation).filter(Transformation.id == transformation_id).first()
    if not t:
        raise HTTPException(status_code=404, detail="Transformation not found")
    db.query(TransformationInput).filter(TransformationInput.transformation_id == transformation_id).delete()
    db.query(TransformationOutput).filter(TransformationOutput.transformation_id == transformation_id).delete()
    db.delete(t)
    db.commit()


@router.post("/execute", response_model=ExecuteTransformationResponse, tags=["execute"])
def execute(body: ExecuteTransformationRequest, db: Session = Depends(get_db)):
    t = db.query(Transformation).filter(Transformation.transformation_key == body.transformation_key).first()
    if not t:
        raise HTTPException(status_code=404, detail=f"Transformation '{body.transformation_key}' not found")
    try:
        return execute_transformation(body.transformation_key, body.inputs, db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
