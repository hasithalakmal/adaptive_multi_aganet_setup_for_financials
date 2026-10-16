import re

def process(*args):
    # expects one argument: currency_original
    if not args:
        return {"valid": False, "description": "No input provided"}
    val = str(args[0])
    if re.fullmatch(r"[A-Z]{3}", val):
        return {"valid": True, "description": "Valid ISO 4217 currency code"}
    return {"valid": False, "description": f"'{val}' is not a three‑letter uppercase code"}