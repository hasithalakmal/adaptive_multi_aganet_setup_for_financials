def process(cash_and_equivalents, current_assets):
    try:
        cash = float(cash_and_equivalents)
        assets = float(current_assets)
        valid = cash <= assets
        return {"valid": valid, "description": "cash_and_equivalents <= current_assets"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric value"}