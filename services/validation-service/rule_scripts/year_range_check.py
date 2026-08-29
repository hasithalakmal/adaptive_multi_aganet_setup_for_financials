def process(*args):
    value = args[0]
    if value is None or str(value).strip() in ("", "nan", "NaN", "null", "Null", "NULL", "None"):
        return {"valid": True, "description": "Skipped (null value)"}
    try:
        year = int(float(str(value).strip()))
    except (ValueError, TypeError):
        return {"valid": False, "description": f"Value '{value}' is not a valid year"}
    if not (2010 <= year <= 2030):
        return {"valid": False, "description": f"Year {year} not in range [2010, 2030]"}
    return {"valid": True, "description": "OK"}
