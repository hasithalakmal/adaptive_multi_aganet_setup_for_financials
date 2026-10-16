def process(ebitda):
    if ebitda is None:
        return {"valid": False, "description": "EBITDA is missing"}
    try:
        val = float(ebitda)
    except (ValueError, TypeError):
        return {"valid": False, "description": "EBITDA is not a valid number"}
    if val < -1e9 or val > 1e12:
        return {"valid": False, "description": "EBITDA out of reasonable range"}
    if val < 0:
        return {"valid": True, "description": "EBITDA is negative (unusual but acceptable)"}
    return {"valid": True, "description": "EBITDA is non-negative"}