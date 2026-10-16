import re

def process(reporting_period):
    if not isinstance(reporting_period, str):
        return {"valid": False, "description": "Input must be a string"}
    if re.match(r"^\d{4}-0?[1-9]$", reporting_period):
        return {"valid": True, "description": "YYYY-MM format"}
    if re.match(r"^\d{4}-Q[1-4]$", reporting_period):
        return {"valid": True, "description": "YYYY-Qn format"}
    return {"valid": False, "description": "Invalid reporting period format"}