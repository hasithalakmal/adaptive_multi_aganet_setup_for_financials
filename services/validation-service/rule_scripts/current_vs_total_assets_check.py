def process(*args):
    current_assets, total_assets = args
    try:
        cur = float(current_assets)
        tot = float(total_assets)
    except Exception:
        return {"valid": False, "description": "Non-numeric input"}
    if cur <= tot:
        return {"valid": True, "description": "OK"}
    return {"valid": False, "description": "current_assets exceeds total_assets"}