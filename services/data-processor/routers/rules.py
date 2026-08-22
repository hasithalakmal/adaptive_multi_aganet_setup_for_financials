from typing import Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from database import get_db
from models import SupplierRuleAssociation, SupplierRuleParam, Supplier
from schemas import CreateSupplierRulesRequest, SupplierRuleAssociationOut, SupplierRuleParamOut

router = APIRouter()


def _build_assoc_out(assoc: SupplierRuleAssociation, db: Session) -> SupplierRuleAssociationOut:
    params = db.query(SupplierRuleParam).filter(SupplierRuleParam.rule_association_id == assoc.id).order_by(SupplierRuleParam.index_number).all()
    return SupplierRuleAssociationOut(
        id=assoc.id,
        supplier_id=assoc.supplier_id,
        country=assoc.country,
        type=assoc.type,
        key_name=assoc.key_name,
        index_number=assoc.index_number,
        is_active=bool(assoc.is_active),
        created_at=assoc.created_at,
        params=[SupplierRuleParamOut(id=p.id, rule_association_id=p.rule_association_id, type=p.type, field_name=p.field_name, index_number=p.index_number) for p in params],
    )


@router.post("/supplier-rules", response_model=list[SupplierRuleAssociationOut], status_code=201, tags=["rules"])
def create_supplier_rules(body: CreateSupplierRulesRequest, db: Session = Depends(get_db)):
    created = []
    for rule in body.rules:
        assoc = SupplierRuleAssociation(
            supplier_id=body.supplier_id,
            country=body.country.upper(),
            type=rule.type,
            key_name=rule.key_name,
            index_number=rule.index_number,
            is_active=int(rule.is_active),
        )
        db.add(assoc)
        db.flush()
        for p in rule.params:
            param = SupplierRuleParam(
                rule_association_id=assoc.id,
                type=p.type,
                field_name=p.field_name,
                index_number=p.index_number,
            )
            db.add(param)
        created.append(assoc)
    db.commit()
    for a in created:
        db.refresh(a)
    return [_build_assoc_out(a, db) for a in created]


@router.get("/supplier-rules", response_model=list[SupplierRuleAssociationOut], tags=["rules"])
def list_supplier_rules(supplier_id: Optional[int] = Query(default=None), db: Session = Depends(get_db)):
    q = db.query(SupplierRuleAssociation)
    if supplier_id is not None:
        q = q.filter(SupplierRuleAssociation.supplier_id == supplier_id)
    assocs = q.order_by(SupplierRuleAssociation.supplier_id, SupplierRuleAssociation.index_number).all()
    return [_build_assoc_out(a, db) for a in assocs]


@router.get("/supplier-rules/{supplier_id}/{country}", response_model=list[SupplierRuleAssociationOut], tags=["rules"])
def get_supplier_rules(supplier_id: int, country: str, db: Session = Depends(get_db)):
    assocs = (
        db.query(SupplierRuleAssociation)
        .filter(
            SupplierRuleAssociation.supplier_id == supplier_id,
            SupplierRuleAssociation.country == country.upper(),
            SupplierRuleAssociation.is_active == 1,
        )
        .order_by(SupplierRuleAssociation.index_number)
        .all()
    )
    return [_build_assoc_out(a, db) for a in assocs]
