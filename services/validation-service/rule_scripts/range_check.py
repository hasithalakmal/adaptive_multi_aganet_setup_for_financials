def process(*args):
    raw, min_raw, max_raw = args[0], args[1], args[2]
    try:
        value = float(str(raw).replace(",", ""))
        min_val = float(str(min_raw).replace(",", ""))
        max_val = float(str(max_raw).replace(",", ""))
    except (ValueError, TypeError) as e:
        return {"valid": False, "description": f"Non-numeric input: {e}"}
    if value < min_val or value > max_val:
        return {"valid": False, "description": f"Value {value} is outside range [{min_val}, {max_val}]"}
    return {"valid": True, "description": "OK"}
