from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import text

from database import get_db
from models import SupplierBatch, Supplier
from schemas import PaginatedResponse

router = APIRouter()


def _get_supplier_name(supplier_batch_id: int, db: Session) -> str:
    batch = db.query(SupplierBatch).filter(SupplierBatch.id == supplier_batch_id).first()
    if not batch:
        raise HTTPException(status_code=404, detail="Supplier batch not found")
    supplier = db.query(Supplier).filter(Supplier.id == batch.supplier_id).first()
    return supplier.supplier_code


def _paginate(engine, table: str, supplier_batch_id: int, version_id: int, page: int, page_size: int, extra_filter: str = "") -> PaginatedResponse:
    offset = (page - 1) * page_size
    base_where = f"supplier_batch_id = :sbid AND version_id = :vid {extra_filter}"

    with engine.connect() as conn:
        total_row = conn.execute(
            text(f"SELECT COUNT(*) FROM `{table}` WHERE {base_where}"),
            {"sbid": supplier_batch_id, "vid": version_id},
        )
        total = total_row.scalar()

        rows = conn.execute(
            text(f"SELECT * FROM `{table}` WHERE {base_where} LIMIT :lim OFFSET :off"),
            {"sbid": supplier_batch_id, "vid": version_id, "lim": page_size, "off": offset},
        )
        records = [dict(r._mapping) for r in rows]

    return PaginatedResponse(total=total, page=page, page_size=page_size, records=records)


@router.get("/results/{supplier_batch_id}/{version_id}", response_model=PaginatedResponse, tags=["results"])
def get_raw_results(
    supplier_batch_id: int,
    version_id: int,
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=500),
    db: Session = Depends(get_db),
):
    supplier_name = _get_supplier_name(supplier_batch_id, db)
    table = f"{supplier_name}_raw_data"
    return _paginate(db.get_bind(), table, supplier_batch_id, version_id, page, page_size)


@router.get("/clean-data/{supplier_batch_id}/{version_id}", response_model=PaginatedResponse, tags=["results"])
def get_clean_data(
    supplier_batch_id: int,
    version_id: int,
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=500),
    db: Session = Depends(get_db),
):
    supplier_name = _get_supplier_name(supplier_batch_id, db)
    table = f"{supplier_name}_clean_data"
    return _paginate(db.get_bind(), table, supplier_batch_id, version_id, page, page_size)


@router.get("/quarantine-data/{supplier_batch_id}/{version_id}", response_model=PaginatedResponse, tags=["results"])
def get_quarantine_data(
    supplier_batch_id: int,
    version_id: int,
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=500),
    db: Session = Depends(get_db),
):
    supplier_name = _get_supplier_name(supplier_batch_id, db)
    table = f"{supplier_name}_quarantine_data"
    return _paginate(db.get_bind(), table, supplier_batch_id, version_id, page, page_size)
