def process(fx_rate_to_usd):
    try:
        value = float(fx_rate_to_usd)
    except Exception:
        return {"valid": False, "description": "fx_rate_to_usd must be a number"}
    if value > 0:
        return {"valid": True, "description": "fx_rate_to_usd is positive"}
    return {"valid": False, "description": "fx_rate_to_usd must be positive"}