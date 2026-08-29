def process(*args):
    value = args[0]
    if value is None or str(value).strip() in ("", "nan", "NaN", "null", "Null", "NULL", "None"):
        return {"outputs": {"value": None}}
    try:
        num = float(value)
    except (ValueError, TypeError):
        return {"outputs": {"value": None}}
    return {"outputs": {"value": num * 1_000_000}}
