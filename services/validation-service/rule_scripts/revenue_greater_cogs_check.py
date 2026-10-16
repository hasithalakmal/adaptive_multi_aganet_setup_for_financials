def process(*args):
    rev, cogs = args[0], args[1]
    try:
        rev_val = float(rev)
        cogs_val = float(cogs)
    except Exception:
        return {"valid": False, "description": "Invalid numeric inputs"}
    if rev_val >= cogs_val:
        return {"valid": True, "description": "Revenue meets or exceeds COGS"}
    return {"valid": False, "description": "Revenue less than COGS"}
