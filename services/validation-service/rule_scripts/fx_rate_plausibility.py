def process(fx_rate_to_usd):
    try:
        rate = float(fx_rate_to_usd)
    except (TypeError, ValueError):
        return {"valid": False, "description": "FX rate is not a valid number"}
    if 0.0001 <= rate <= 1000:
        return {"valid": True, "description": "FX rate is within plausible range"}
    return {"valid": False, "description": "FX rate outside plausible range (0.0001 to 1000)"}