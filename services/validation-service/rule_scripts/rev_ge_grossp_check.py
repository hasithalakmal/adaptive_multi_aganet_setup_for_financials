def process(*args):
    rev, grossp = args
    try:
        rev_val, gp_val = float(rev), float(grossp)
    except Exception:
        return {"valid": False, "description": "non-numeric input"}
    if rev_val >= gp_val:
        return {"valid": True, "description": "Revenue >= Gross Profit"}
    return {"valid": False, "description": "Revenue < Gross Profit"}