def process(*args):
    code = args[0] if len(args) > 0 else None
    if isinstance(code, str) and len(code) == 3 and code.isalpha() and code.isupper():
        return {"valid": True, "description": f"{code} is a valid ISO 4217 code"}
    return {"valid": False, "description": f"{code} is not a valid 3-character ISO 4217 code"}