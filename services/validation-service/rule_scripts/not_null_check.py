def process(*args):
    value = args[0]
    if value is None or str(value).strip() in ("", "nan", "NaN", "null", "Null", "NULL", "None"):
        return {"valid": False, "description": "Value must not be null or empty"}
    return {"valid": True, "description": "OK"}
