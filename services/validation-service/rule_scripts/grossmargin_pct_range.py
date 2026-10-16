def process(*args):
    try:
        val = float(args[0])
    except Exception:
        return {"valid": False, "description": "Invalid number"}
    if 0 <= val <= 100:
        return {"valid": True, "description": ""}
    return {"valid": False, "description": "grossmarginpct out of range"}