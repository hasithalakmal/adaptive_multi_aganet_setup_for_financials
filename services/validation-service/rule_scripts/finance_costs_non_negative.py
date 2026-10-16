import math

def process(finance_costs):
    if not isinstance(finance_costs, (int, float)) or isinstance(finance_costs, bool):
        return {"valid": False, "description": "Input must be a non-negative number"}
    if math.isnan(finance_costs) or math.isinf(finance_costs):
        return {"valid": False, "description": "Input must be a finite number"}
    if finance_costs < 0:
        return {"valid": False, "description": "Value must be non-negative"}
    return {"valid": True, "description": "Value is a valid non-negative number"}