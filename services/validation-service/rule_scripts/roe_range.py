def process(*args):
    roe = args[0] if args else None
    try:
        val = float(roe)
    except (TypeError, ValueError):
        return {"valid": False, "description": "ROE must be a number"}
    if -1.0 <= val <= 1.0:
        return {"valid": True, "description": "ROE is within range"}
    return {"valid": False, "description": "ROE out of range"}