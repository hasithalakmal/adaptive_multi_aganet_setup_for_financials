def process(*args):
    if len(args) != 2:
        return {"valid": False, "description": "Expected 2 arguments: grossp, rev"}
    grossp, rev = args
    try:
        grossp = float(grossp)
        rev = float(rev)
    except Exception:
        return {"valid": False, "description": "Inputs must be numeric"}
    if rev == 0:
        return {"valid": False, "description": "Revenue cannot be zero"}
    gm = grossp / rev
    return {"valid": True, "description": f"Gross margin calculated as {gm:.6f}"}
