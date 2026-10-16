def process(*args):
    y = args[0] if args else None
    try:
        y = int(y)
    except Exception:
        return {"valid": False, "description": "reporting_year must be an integer"}
    import datetime
    now = datetime.datetime.now().year
    if 1900 <= y <= now:
        return {"valid": True, "description": "reporting_year is within the valid range"}
    return {"valid": False, "description": f"reporting_year {y} out of range (1900-{now})"}
