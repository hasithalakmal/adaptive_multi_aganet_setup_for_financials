def process(*args):
    cogs, revenue = args[0], args[1]
    try:
        cogs_f = float(cogs)
        rev_f = float(revenue)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid numeric input"}
    if cogs_f == rev_f:
        return {"valid": True, "description": "COGS equals revenue"}
    if cogs_f < rev_f:
        return {"valid": True, "description": "COGS is within revenue"}
    return {"valid": False, "description": "COGS exceeds revenue"}