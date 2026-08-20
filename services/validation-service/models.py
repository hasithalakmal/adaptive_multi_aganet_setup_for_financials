from sqlalchemy import Column, Integer, String, Text, ForeignKey, TIMESTAMP, Enum, UniqueConstraint, func
from database import Base


class MethodParam(Base):
    __tablename__ = "method_params"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    data_type = Column(Enum("INT", "DECIMAL", "TEXT", "BOOLEAN", "DATA_FRAME"), nullable=False)


class Rule(Base):
    __tablename__ = "rules"
    id = Column(Integer, primary_key=True, autoincrement=True)
    rule_key = Column(String(500), unique=True, nullable=False)
    rule_descrtiption = Column(Text, nullable=True)
    rule_file_path = Column(String(1000), nullable=False)
    type = Column(Enum("SINGLE_FIELD", "MULTI_FIELD", "MULTI_RAW"), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())


class RuleInput(Base):
    __tablename__ = "rule_inputs"
    rule_id = Column(Integer, ForeignKey("rules.id"), primary_key=True)
    input_param_id = Column(Integer, ForeignKey("method_params.id"), primary_key=True)
    is_required = Column(Integer, nullable=False, default=1)
    index_number = Column(Integer, nullable=False, default=0)

    __table_args__ = (
        UniqueConstraint("input_param_id", "rule_id", "index_number", name="uk_input_index"),
    )
