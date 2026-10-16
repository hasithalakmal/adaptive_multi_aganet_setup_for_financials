def process(*args):
    ce, cf = args
    try:
        ce_val = float(ce)
        cf_val = float(cf)
    except Exception:
        return {"valid": False, "description": "Inputs must be numeric"}
    if ce_val <= abs(cf_val):
        return {"valid": True, "description": "Capital expenditure within limits"}
    return {"valid": False, "description": "Capital expenditure exceeds absolute cash from investments"}