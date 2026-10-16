def process(*args):
    roe, roa = args
    try:
        roe_f = float(roe); roa_f = float(roa)
    except Exception:
        return {"valid": False, "description": "Inputs must be numeric"}
    if 0 <= roe_f <= 1 and 0 <= roa_f <= 1:
        return {"valid": True, "description": "Both values within [0,1]"}
    return {"valid": False, "description": "Values out of range [0,1]"}
