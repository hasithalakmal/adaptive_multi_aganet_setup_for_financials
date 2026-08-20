from sqlalchemy import Column, Integer, String, Text, ForeignKey, TIMESTAMP, UniqueConstraint, func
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


class SupplierBatchInput(Base):
    __tablename__ = "supplier_batch_input"
    id = Column(Integer, primary_key=True, autoincrement=True)
    supplier_batch_id = Column(Integer, ForeignKey("supplier_batch.id"), nullable=False)
    version_id = Column(Integer, nullable=False, default=1)
    input_file_type = Column(String(45), nullable=False)
    input_file_path = Column(String(1000), nullable=False)
    output_file_path = Column(String(1000), nullable=False)
    notes = Column(Text, nullable=True)
    created_at = Column(TIMESTAMP, server_default=func.now())

    __table_args__ = (
        UniqueConstraint("supplier_batch_id", "version_id", name="uk_supplier_batch_and_version"),
    )


class SupplierBatchOutput(Base):
    __tablename__ = "supplier_batch_output"
    id = Column(Integer, primary_key=True, autoincrement=True)
    supplier_batch_id = Column(Integer, ForeignKey("supplier_batch.id"), nullable=False)
    version_id = Column(Integer, nullable=False)
    clean_file_path = Column(String(1000), nullable=False)
    qurantine_file_path = Column(String(1000), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())

    __table_args__ = (
        UniqueConstraint("supplier_batch_id", "version_id", name="uk_batch_and_version"),
    )
