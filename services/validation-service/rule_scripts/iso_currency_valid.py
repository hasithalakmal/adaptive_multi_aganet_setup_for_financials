def process(*args):
    code = args[0]
    valid = isinstance(code, str) and len(code) == 3 and code.isalpha() and code.isupper()
    return {"valid": valid, "description": f"{code} is a valid ISO 4217 code" if valid else f"Invalid ISO 4217 code: {code}"}