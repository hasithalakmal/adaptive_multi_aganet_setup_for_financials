def process(operating_expenses_usd_m):
    valid = operating_expenses_usd_m is not None and operating_expenses_usd_m >= 0
    return {"valid": valid, "description": "operating_expenses_usd_m must be non-negative"}