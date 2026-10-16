def process(*args):
    code = args[0] if args else None
    valid = isinstance(code, str) and code.isalpha() and len(code) == 3 and code.isupper()
    return {"valid": valid, "description": f"'{code}' is a valid ISO 4217 currency code" if valid else f"'{code}' is not a valid ISO 4217 currency code"}