import re

def process(reporting_currency):
    if not isinstance(reporting_currency, str):
        return {"valid": False, "description": "Input must be a string"}
    if re.fullmatch(r'[A-Z]{3}', reporting_currency):
        return {"valid": True, "description": "Valid ISO 4217 currency code"}
    return {"valid": False, "description": f"'{reporting_currency}' is not a valid ISO 4217 code (3 uppercase letters)"}