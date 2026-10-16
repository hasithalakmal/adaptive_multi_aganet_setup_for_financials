def process(*args):
    revenue, cogs = args
    try:
        rev = float(revenue)
        cogs_val = float(cogs)
    except (TypeError, ValueError):
        return {"valid": False, "description": "non-numeric inputs"}
    if cogs_val <= rev:
        return {"valid": True, "description": "COGS <= revenue"}
    else:
        return {"valid": False, "description": "COGS exceeds revenue"}
