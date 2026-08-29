from fastapi import APIRouter, Depends, HTTPException
import pandas as pd
from sqlalchemy.orm import Session

from database import get_db
from schemas import ProcessRequest, ProcessResult, ProcessCorrectionRequest, CorrectionResult, CreateTablesRequest
from services.process_engine import process_batch
from services.correction_engine import process_correction
from services.table_factory import create_supplier_tables

router = APIRouter()


@router.post("/process", response_model=ProcessResult, tags=["process"])
def run_process(body: ProcessRequest, db: Session = Depends(get_db)):
    try:
        return process_batch(body.supplier_batch_id, body.version_id, db, profile_name=body.profile_name, fm_batch_id=body.fm_batch_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/process-correction", response_model=CorrectionResult, tags=["process"])
def run_correction(body: ProcessCorrectionRequest, db: Session = Depends(get_db)):
    try:
        return process_correction(body.supplier_batch_id, body.version_id, db)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/create-tables", tags=["process"])
def create_tables(body: CreateTablesRequest, db: Session = Depends(get_db)):
    try:
        df = pd.read_csv(body.csv_file_path, dtype=str, nrows=100).fillna("")
        result = create_supplier_tables(body.supplier_name.lower(), df, db.get_bind())
        return result
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail=f"CSV file not found: {body.csv_file_path}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
