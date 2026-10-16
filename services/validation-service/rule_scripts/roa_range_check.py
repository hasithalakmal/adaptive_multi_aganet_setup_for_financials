def process(*args):
    if len(args) != 1:
        return {"valid": False, "description": "Expected 1 argument"}
    roa = args[0]
    try:
        val = float(roa)
    except Exception:
        return {"valid": False, "description": "ROA not numeric"}
    if -1 <= val <= 5:
        return {"valid": True, "description": "ROA within acceptable range"}
    return {"valid": False, "description": f"ROA {val} out of range (-1 to 5)"}