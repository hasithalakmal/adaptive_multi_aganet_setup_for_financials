def process(*args):
    ca, cl = args
    if not isinstance(ca, (int, float)) or not isinstance(cl, (int, float)):
        return {"valid": False, "description": "Inputs must be numeric."}
    if cl <= 0:
        return {"valid": False, "description": "Current Liabilities must be positive."}
    ratio = ca / cl
    if ratio <= 0:
        return {"valid": False, "description": "Current Ratio must be positive (insolvency)."}
    if ratio > 100:
        return {"valid": False, "description": "Extreme Current Ratio detected (>100)."}
    return {"valid": True, "description": f"Current Ratio is {ratio:.2f}, reasonable."}