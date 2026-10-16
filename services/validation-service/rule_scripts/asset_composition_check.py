def process(*args):
    try:
        total, tangible, intangible, current = [float(x) for x in args]
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric input"}
    threshold = 0.95
    if total <= (tangible + intangible + current):
        msg = "total_assets {} <= sum {}".format(total, tangible + intangible + current)
        return {"valid": True, "description": msg}
    return {"valid": False, "description": "total_assets {} > tangible+intangible+current sum".format(total)}