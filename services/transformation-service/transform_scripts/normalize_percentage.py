def process(*args):
    value = args[0]
    if value is None or str(value).strip() in ("", "nan", "NaN", "null", "Null", "NULL", "None"):
        return {"outputs": {"value": None}}
    try:
        num = float(value)
    except (ValueError, TypeError):
        return {"outputs": {"value": None}}
    # If value looks like it's already a decimal fraction (|value| <= 1), leave as is.
    # If it's a whole-number percentage (|value| > 1), divide by 100.
    if abs(num) > 1:
        num = num / 100.0
    return {"outputs": {"value": num}}
