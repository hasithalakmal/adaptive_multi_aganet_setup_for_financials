def process(*args):
    value = args[0]
    min_val = args[1]
    max_val = args[2]
    if value is None or str(value).strip() in ("", "nan", "NaN", "null", "Null", "NULL", "None"):
        return {"valid": True, "description": "Skipped (null value)"}
    try:
        num = float(value)
        lo = float(min_val)
        hi = float(max_val)
    except (ValueError, TypeError):
        return {"valid": False, "description": f"Non-numeric value: '{value}'"}
    if not (lo <= num <= hi):
        return {"valid": False, "description": f"Value {num} not in range [{lo}, {hi}]"}
    return {"valid": True, "description": "OK"}
