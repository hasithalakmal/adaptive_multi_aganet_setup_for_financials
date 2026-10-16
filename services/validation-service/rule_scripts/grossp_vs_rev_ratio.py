def process(*args):
    if len(args) != 2:
        return {"valid": False, "description": "Expected 2 arguments"}
    grossp, rev = args
    try:
        g = float(grossp)
        r = float(rev)
    except Exception:
        return {"valid": False, "description": "Non-numeric input"}
    if g <= r:
        return {"valid": True, "description": "Gross profit is within revenue"}
    else:
        return {"valid": False, "description": "Gross profit exceeds revenue"}