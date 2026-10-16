import re

def process(*args):
    code = args[0] if args else None
    if not isinstance(code, str) or len(code) != 3 or not code.isalpha() or not code.isupper():
        return {"valid": False, "description": "Must be a 3-letter uppercase ISO 4217 code"}
    if not re.match(r"^[A-Z]{3}$", code):
        return {"valid": False, "description": "Must contain only uppercase alphabetic characters"}
    return {"valid": True, "description": code + " is a valid ISO 4217 currency code"}