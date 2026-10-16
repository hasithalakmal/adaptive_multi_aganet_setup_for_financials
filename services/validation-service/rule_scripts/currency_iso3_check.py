import re
def process(*args):
    curr = args[0] if args else None
    if not curr or not isinstance(curr, str):
        return {"valid": False, "description": "Currency must be a non-null string"}
    curr_str = curr.upper().strip()
    match = bool(re.fullmatch(r'[A-Z]{3}', curr_str))
    return {"valid": match, "description": f"Currency '{curr}' is {'a valid' if match else 'not a valid'} 3-letter ISO 4217 code"}