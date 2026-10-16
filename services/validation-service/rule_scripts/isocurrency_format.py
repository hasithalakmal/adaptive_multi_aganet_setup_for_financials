import re

def process(currency_reported):
    if not isinstance(currency_reported, str):
        return {"valid": False, "description": "Not a string"}
    if len(currency_reported) != 3:
        return {"valid": False, "description": "Must be 3 characters"}
    if not currency_reported.isalpha():
        return {"valid": False, "description": "Must be alphabetic"}
    if currency_reported != currency_reported.upper():
        return {"valid": False, "description": "Must be uppercase"}
    return {"valid": True, "description": "Valid ISO currency code format"}