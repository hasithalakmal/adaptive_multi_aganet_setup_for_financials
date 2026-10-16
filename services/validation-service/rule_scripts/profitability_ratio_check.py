def process(profit_before_tax, gross_earnings):
    try:
        profit = float(profit_before_tax)
        gross = float(gross_earnings)
    except Exception:
        return {"valid": False, "description": "Inputs must be numeric"}
    if profit <= gross:
        return {"valid": True, "description": "profit_before_tax is not greater than gross_earnings"}
    return {"valid": False, "description": "profit_before_tax exceeds gross_earnings"}
