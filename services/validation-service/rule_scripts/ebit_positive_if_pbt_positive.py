def process(profit_before_tax, profit_before_interest_tax):
    if profit_before_tax is None or profit_before_interest_tax is None:
        return {"valid": True, "description": "Null values present; skipping check."}
    try:
        pbt = float(profit_before_tax)
        pbit = float(profit_before_interest_tax)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Input values must be numeric."}
    if pbt > 0 and pbit < 0:
        return {"valid": False, "description": "Profit before tax is positive but profit before interest and tax is negative."}
    return {"valid": True, "description": "Validation passed."}