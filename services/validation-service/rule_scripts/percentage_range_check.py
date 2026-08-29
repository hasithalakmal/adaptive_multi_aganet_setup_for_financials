def process(*args):
    value = args[0]
    if value is None or str(value).strip() in ("", "nan", "NaN", "null", "Null", "NULL", "None"):
        return {"valid": True, "description": "Skipped (null value)"}
    try:
        num = float(value)
    except (ValueError, TypeError):
        return {"valid": False, "description": f"Value '{value}' is not numeric"}
    if not (-100.0 <= num <= 100.0):
        return {"valid": False, "description": f"Percentage {num} not in range [-100, 100]"}
    return {"valid": True, "description": "OK"}
