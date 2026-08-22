def process(*args):
    raw = args[0]
    try:
        value = float(str(raw).replace(",", ""))
    except (ValueError, TypeError):
        return {"valid": False, "description": f"Value '{raw}' is not a valid number"}
    if value <= 0:
        return {"valid": False, "description": f"Value {value} must be > 0 (strictly positive)"}
    return {"valid": True, "description": "OK"}
