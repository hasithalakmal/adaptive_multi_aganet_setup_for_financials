import re

def process(*args):
    code = args[0]
    if isinstance(code, str) and re.fullmatch(r'[A-Z]{3}', code):
        return {"valid": True, "description": "Valid ISO 4217 currency code"}
    return {"valid": False, "description": "Not a valid 3-letter ISO 4217 currency code"}