def process(*args):
    """Rounds a numeric value to 2 decimal places."""
    value = args[0]
    if value is None or str(value).strip() == "":
        return {"outputs": {"value": None}}
    try:
        result = round(float(str(value).replace(",", "")), 2)
        return {"outputs": {"value": result}}
    except (ValueError, TypeError):
        return {"outputs": {"value": None}}
