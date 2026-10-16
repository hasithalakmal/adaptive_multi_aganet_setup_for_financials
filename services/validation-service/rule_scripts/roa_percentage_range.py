def process(*args):
    try:
        roa = float(args[0])
    except Exception:
        return {"valid": False, "description": "ROA must be a numeric value"}
    if 0 <= roa <= 100:
        return {"valid": True, "description": "ROA is within the valid range"}
    return {"valid": False, "description": "ROA must be between 0 and 100 percent"}