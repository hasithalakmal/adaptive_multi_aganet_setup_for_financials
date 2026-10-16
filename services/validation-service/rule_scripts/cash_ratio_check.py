def process(*args):
    cash, current_assets = args
    if not isinstance(current_assets, (int, float)) or not isinstance(cash, (int, float)):
        return {"valid": False, "description": "Inputs must be numeric."}
    if current_assets == 0:
        return {"valid": False, "description": "Current assets cannot be zero."}
    if cash > current_assets:
        return {"valid": False, "description": "Cash and equivalents cannot exceed current assets."}
    return {"valid": True, "description": "Validation passed."}