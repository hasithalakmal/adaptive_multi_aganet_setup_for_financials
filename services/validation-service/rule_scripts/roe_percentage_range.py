def process(*args):
    try:
        roe = float(args[0])
    except Exception:
        return {"valid": False, "description": "ROE is not a number"}
    if 0 <= roe <= 100:
        return {"valid": True, "description": "ROE within acceptable range"}
    return {"valid": False, "description": "ROE out of range (0-100)"}