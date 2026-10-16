def process(*args):
    eps = args[0]
    try:
        val = float(eps)
    except Exception:
        return {"valid": False, "description": "EPS must be a number"}
    if val < 0:
        return {"valid": False, "description": "EPS must be non-negative"}
    return {"valid": True, "description": ""}