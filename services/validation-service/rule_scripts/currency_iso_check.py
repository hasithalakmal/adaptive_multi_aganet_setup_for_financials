import re
def process(*args):
    currency = args[0]
    valid = isinstance(currency, str) and bool(re.fullmatch(r'[A-Z]{3}', currency))
    return {"valid": valid, "description": "Valid ISO 4217 currency code" if valid else "Invalid currency code"}