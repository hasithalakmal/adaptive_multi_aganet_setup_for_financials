def process(*args):
    headcount = args[0] if args else None
    if headcount is None:
        return {"valid": False, "description": "headcount is None"}
    try:
        hc = float(headcount)
    except (ValueError, TypeError):
        return {"valid": False, "description": "headcount is not a number"}
    if hc > 0:
        return {"valid": True, "description": "headcount is greater than zero"}
    else:
        return {"valid": False, "description": "headcount is not greater than zero"}