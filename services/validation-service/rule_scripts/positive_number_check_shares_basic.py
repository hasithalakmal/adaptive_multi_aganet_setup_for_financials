def process(shares_basic_m):
    try:
        val = float(shares_basic_m)
    except Exception:
        return {"valid": False, "description": "shares_basic_m not numeric"}
    if val <= 0:
        return {"valid": False, "description": "shares_basic_m must be positive"}
    return {"valid": True, "description": "valid"}
