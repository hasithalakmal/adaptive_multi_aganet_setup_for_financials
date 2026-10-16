import re

def process(currency_original):
    if not isinstance(currency_original, str):
        return {"valid": False, "description": "Must be a string"}
    pattern = re.compile(r'^[A-Z]{3}$')
    if pattern.match(currency_original):
        return {"valid": True, "description": "Valid ISO 4217 currency code"}
    return {"valid": False, "description": "Invalid ISO 4217 currency code format"}