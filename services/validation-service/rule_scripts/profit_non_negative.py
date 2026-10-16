def process(**kwargs):
    val = kwargs.get('gross_profit_usd_m')
    if val is None:
        return {"valid": False, "description": "gross_profit_usd_m is None"}
    try:
        numeric = float(val)
    except (TypeError, ValueError):
        return {"valid": False, "description": "gross_profit_usd_m is not numeric"}
    valid = numeric >= 0
    return {"valid": valid, "description": "Gross profit is non-negative" if valid else "Gross profit is negative"}