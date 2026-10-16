def process(ebitda_usd_m, ebit_usd_m, interest_expense_usd_m):
    if ebitda_usd_m is None or ebit_usd_m is None:
        return {"valid": False, "description": "EBITDA or EBIT is missing"}
    exp = interest_expense_usd_m if interest_expense_usd_m is not None else 0
    if exp > 0 and ebit_usd_m >= ebitda_usd_m:
        return {"valid": False, "description": "EBIT should be less than EBITDA when interest expense is positive"}
    return {"valid": True, "description": "EBIT <= EBITDA or no positive interest expense"}