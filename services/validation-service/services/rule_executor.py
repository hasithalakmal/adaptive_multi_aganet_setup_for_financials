import importlib.util
import sys
from pathlib import Path
from sqlalchemy.orm import Session
from models import Rule, RuleInput, MethodParam
from schemas import ExecuteRuleResponse


def execute_rule(rule_key: str, inputs: dict, db: Session) -> ExecuteRuleResponse:
    rule = db.query(Rule).filter(Rule.rule_key == rule_key).first()
    if not rule:
        raise ValueError(f"Rule '{rule_key}' not found")

    # Load rule inputs ordered by index_number
    rule_inputs = (
        db.query(RuleInput, MethodParam)
        .join(MethodParam, RuleInput.input_param_id == MethodParam.id)
        .filter(RuleInput.rule_id == rule.id)
        .order_by(RuleInput.index_number)
        .all()
    )

    # Build positional args list from inputs dict in insertion order.
    # The data processor sends inputs keyed by supplier field names (not generic
    # param names), ordered by index_number. Use dict insertion order to build
    # the positional args list, ignoring param.name.
    args = list(inputs.values())

    # Dynamically import and execute the rule file
    file_path = Path(rule.rule_file_path)
    if not file_path.exists():
        return ExecuteRuleResponse(valid=False, description=f"Rule file not found: {file_path}")

    try:
        module_name = f"rule_{rule.rule_key}"
        spec = importlib.util.spec_from_file_location(module_name, file_path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        spec.loader.exec_module(module)
        result = module.process(*args)
        return ExecuteRuleResponse(valid=bool(result.get("valid", False)), description=str(result.get("description", "")))
    except Exception as e:
        return ExecuteRuleResponse(valid=False, description=f"execution error: {e}")
