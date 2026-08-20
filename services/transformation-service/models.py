from sqlalchemy import Column, Integer, String, Text, ForeignKey, TIMESTAMP, Enum, UniqueConstraint, func
from database import Base


class MethodParam(Base):
    __tablename__ = "method_params"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    data_type = Column(Enum("INT", "DECIMAL", "TEXT", "BOOLEAN", "DATA_FRAME"), nullable=False)


class Transformation(Base):
    __tablename__ = "transformations"
    id = Column(Integer, primary_key=True, autoincrement=True)
    transformation_key = Column(String(500), unique=True, nullable=False)
    descrtiption = Column(Text, nullable=True)
    transfomation_file_path = Column(String(1000), nullable=False)
    type = Column(Enum("SINGLE_FIELD", "MULTI_FIELD"), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())


class TransformationInput(Base):
    __tablename__ = "transformation_inputs"
    transformation_id = Column(Integer, ForeignKey("transformations.id"), primary_key=True)
    param_id = Column(Integer, ForeignKey("method_params.id"), primary_key=True)
    index_number = Column(Integer, nullable=False, primary_key=True)
    is_required = Column(Integer, nullable=False, default=1)

    __table_args__ = (
        UniqueConstraint("transformation_id", "param_id", "index_number", name="uk_input_index"),
    )


class TransformationOutput(Base):
    __tablename__ = "transformation_outputs"
    transformation_id = Column(Integer, ForeignKey("transformations.id"), primary_key=True)
    param_id = Column(Integer, ForeignKey("method_params.id"), primary_key=True)
    index_number = Column(Integer, nullable=False, primary_key=True)
