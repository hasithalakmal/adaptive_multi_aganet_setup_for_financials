def process(*args):
    cash, current_assets = args
    if cash is None or current_assets is None:
        return {"valid": True, "description": "Values are null, skipping check"}
    try:
        cash = float(cash)
        current_assets = float(current_assets)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric format in input values"}
    valid = cash <= current_assets
    return {"valid": valid, "description": "Cash should be part of Current Assets"}