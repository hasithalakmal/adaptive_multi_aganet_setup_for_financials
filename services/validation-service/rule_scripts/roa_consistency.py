def process(*args):
    netinc, roa = args
    if roa is None or netinc is None:
        return {"valid": True, "description": "Missing values, skipping sign check"}
    if not isinstance(netinc, (int, float)) or not isinstance(roa, (int, float)):
        return {"valid": False, "description": "Invalid types for numeric comparison"}
    if netinc == 0:
        valid = abs(roa) < 0.001
    else:
        valid = (netinc > 0 and roa > 0) or (netinc < 0 and roa < 0)
    return {"valid": valid, "description": "ROA sign must match Net Income sign (assuming positive assets)"}