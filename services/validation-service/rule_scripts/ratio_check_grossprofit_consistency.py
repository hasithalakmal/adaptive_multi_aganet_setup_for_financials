def process(rev, grossp):
    try:
        rev_f = float(rev)
        gp_f = float(grossp)
    except Exception:
        return {"valid": False, "description": "Inputs must be numeric"}
    if gp_f < 0:
        return {"valid": False, "description": "Gross profit cannot be negative"}
    if gp_f > rev_f:
        return {"valid": False, "description": "Gross profit exceeds revenue"}
    return {"valid": True, "description": "Gross profit is consistent with revenue"}
