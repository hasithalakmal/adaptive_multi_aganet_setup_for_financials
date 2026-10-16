def process(*args):
    try:
        dps, eps = args
        dps = float(dps)
        eps = float(eps)
    except Exception:
        return {"valid": False, "description": "Inputs must be numeric"}
    if dps <= eps:
        return {"valid": True, "description": "DPS is not greater than EPS"}
    return {"valid": False, "description": "DPS exceeds EPS"}