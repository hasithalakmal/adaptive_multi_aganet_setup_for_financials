def process(*args):
    rev, grossp = args
    try:
        rev_val = float(rev)
        gp_val = float(grossp)
    except Exception:
        return {"valid": False, "description": "Input values must be numeric"}
    if gp_val <= rev_val:
        return {"valid": True, "description": "Gross profit does not exceed revenue"}
    else:
        return {"valid": False, "description": "Gross profit exceeds revenue"}