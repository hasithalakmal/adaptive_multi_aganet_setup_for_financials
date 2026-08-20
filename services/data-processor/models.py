from sqlalchemy import Column, Integer, String, TIMESTAMP, Enum, ForeignKey, func
from database import Base


class Supplier(Base):
    __tablename__ = "suppliers"
    id = Column(Integer, primary_key=True, autoincrement=True)
    supplier_code = Column(String(45), unique=True, nullable=False)


class SupplierBatch(Base):
    __tablename__ = "supplier_batch"
    id = Column(Integer, primary_key=True, autoincrement=True)
    supplier_batch_id = Column(String(100), unique=True, nullable=False)
    supplier_id = Column(Integer, ForeignKey("suppliers.id"), nullable=False)
    country = Column(String(3), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())


class SupplierRuleAssociation(Base):
    __tablename__ = "supplier_rule_association"
    id = Column(Integer, primary_key=True, autoincrement=True)
    supplier_id = Column(Integer, ForeignKey("suppliers.id"), nullable=False)
    country = Column(String(3), nullable=False)
    type = Column(Enum("TRANSFORM", "VALIDATE"), nullable=False)
    key_name = Column(String(500), nullable=False)
    index_number = Column(Integer, nullable=False)
    is_active = Column(Integer, nullable=False, default=1)
    created_at = Column(TIMESTAMP, server_default=func.now())


class SupplierRuleParam(Base):
    __tablename__ = "supplier_rule_params"
    id = Column(Integer, primary_key=True, autoincrement=True)
    rule_association_id = Column(Integer, ForeignKey("supplier_rule_association.id"), nullable=False)
    type = Column(Enum("INPUT", "OUTPUT"), nullable=False)
    field_name = Column(String(100), nullable=False)
    index_number = Column(Integer, nullable=False)
