def process(*args):
    revenue, cogs = args
    try:
        rev = float(revenue)
        cog = float(cogs)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Non-numeric values"}
    if rev >= cog:
        return {"valid": True, "description": "Revenue >= COGS"}
    return {"valid": False, "description": "Revenue < COGS"}