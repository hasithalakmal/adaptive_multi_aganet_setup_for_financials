def process(*args):
    try:
        year = int(args[0])
    except Exception:
        return {"valid": False, "description": "Invalid year format"}
    if 1900 <= year <= 2100:
        return {"valid": True, "description": "Year within range"}
    return {"valid": False, "description": f"Year {year} out of range (1900-2100)"}