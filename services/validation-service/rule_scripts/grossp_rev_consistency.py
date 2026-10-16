def process(*args):
    rev, grossp = args
    try:
        rev_val = float(rev)
        grossp_val = float(grossp)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid numeric input"}
    if grossp_val <= rev_val:
        return {"valid": True, "description": "Gross profit does not exceed revenue"}
    return {"valid": False, "description": "Gross profit exceeds revenue"}