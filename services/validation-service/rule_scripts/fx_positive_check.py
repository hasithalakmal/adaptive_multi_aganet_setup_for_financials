def process(*args):
    fx_rate_to_usd = args[0]
    try:
        val = float(fx_rate_to_usd)
        if val > 0:
            return {"valid": True, "description": "Positive rate"}
        else:
            return {"valid": False, "description": "Rate must be positive"}
    except Exception:
        return {"valid": False, "description": "Invalid number"}
