def process(*args):
    fy = args[0] if args else None
    try:
        year = int(fy)
    except Exception:
        return {"valid": False, "description": "Fiscal year end is not an integer"}
    if 1900 <= year <= 2100:
        return {"valid": True, "description": "Fiscal year end is within the valid range"}
    return {"valid": False, "description": f"Fiscal year {year} out of range (1900-2100)"}