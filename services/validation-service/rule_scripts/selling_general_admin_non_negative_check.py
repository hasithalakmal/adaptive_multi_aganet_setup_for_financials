def process(*args):
    if not args:
        return {"valid": False, "description": "no input"}
    val = args[0]
    try:
        num = float(val)
    except Exception:
        return {"valid": False, "description": "invalid number"}
    return {"valid": num >= 0, "description": "selling_general_admin is non-negative" if num >= 0 else "selling_general_admin is negative"}
