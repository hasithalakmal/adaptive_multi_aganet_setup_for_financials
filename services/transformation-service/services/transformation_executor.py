import importlib.util
import sys
from pathlib import Path
from sqlalchemy.orm import Session
from models import Transformation, TransformationInput, TransformationOutput, MethodParam
from schemas import ExecuteTransformationResponse


def execute_transformation(transformation_key: str, inputs: dict, db: Session) -> ExecuteTransformationResponse:
    transformation = db.query(Transformation).filter(Transformation.transformation_key == transformation_key).first()
    if not transformation:
        raise ValueError(f"Transformation '{transformation_key}' not found")

    # Load input params ordered by index_number
    input_rows = (
        db.query(TransformationInput, MethodParam)
        .join(MethodParam, TransformationInput.param_id == MethodParam.id)
        .filter(TransformationInput.transformation_id == transformation.id)
        .order_by(TransformationInput.index_number)
        .all()
    )

    args = [inputs.get(param.name) for _, param in input_rows]

    file_path = Path(transformation.transfomation_file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"Transform script not found: {file_path}")

    try:
        module_name = f"transform_{transformation.transformation_key}"
        spec = importlib.util.spec_from_file_location(module_name, file_path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        spec.loader.exec_module(module)
        result = module.process(*args)
        return ExecuteTransformationResponse(outputs=result if isinstance(result, dict) else {})
    except Exception as e:
        raise RuntimeError(f"execution error: {e}")
