def process(*args):
    dps = args[0]
    if dps is None:
        return {"valid": False, "description": "dps is None"}
    try:
        v = float(dps)
    except (TypeError, ValueError):
        return {"valid": False, "description": f"dps is not numeric: {dps!r}"}
    if v < 0:
        return {"valid": False, "description": f"dps is negative: {v}"}
    return {"valid": True, "description": f"dps is non-negative: {v}"}