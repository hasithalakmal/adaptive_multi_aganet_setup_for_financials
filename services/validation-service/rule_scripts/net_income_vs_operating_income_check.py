def process(*args):
    try:
        netinc, opinc = args
    except Exception:
        return {"valid": False, "description": "Incorrect number of arguments"}
    if not isinstance(netinc, (int, float)) or not isinstance(opinc, (int, float)):
        return {"valid": False, "description": "Inputs must be numeric"}
    # Allow net income up to 5% higher than operating income
    max_allowed = opinc * 1.05
    if netinc < 0:
        return {"valid": False, "description": "Net income cannot be negative"}
    if netinc <= max_allowed:
        return {"valid": True, "description": "Net income within acceptable range"}
    return {"valid": False, "description": f"Net income ({netinc}) exceeds allowed limit ({max_allowed:.2f})"}