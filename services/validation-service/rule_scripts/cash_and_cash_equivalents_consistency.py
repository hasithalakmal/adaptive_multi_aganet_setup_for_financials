def process(*args):
    cash, current_assets = args
    try:
        cash_val = float(cash)
        current_val = float(current_assets)
    except Exception:
        return {"valid": False, "description": "non-numeric inputs"}
    if cash_val <= current_val:
        return {"valid": True, "description": "cash is less than or equal to current assets"}
    else:
        return {"valid": False, "description": "cash exceeds current assets"}
