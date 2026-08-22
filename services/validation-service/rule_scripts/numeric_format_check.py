def process(*args):
    raw = args[0]
    if raw is None:
        return {"valid": False, "description": "Value is null"}
    cleaned = str(raw).strip().replace(",", "")
    try:
        float(cleaned)
        return {"valid": True, "description": "OK"}
    except ValueError:
        return {"valid": False, "description": f"Value '{raw}' is not a valid number format"}
