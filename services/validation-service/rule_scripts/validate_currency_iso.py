import re
def process(*args):
    code = args[0]
    if not isinstance(code, str):
        return {"valid": False, "description": "Input must be a string"}
    code_upper = code.upper()
    if re.fullmatch(r'[A-Z]{3}', code_upper):
        return {"valid": True, "description": f"Valid ISO 4217 currency code: {code_upper}"}
    else:
        return {"valid": False, "description": f"Invalid currency code format: {code}"}