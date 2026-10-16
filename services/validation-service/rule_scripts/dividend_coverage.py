def process(*args):
    div_per_share, shares_m, net_income_m = args
    if any(x is None or x < 0 for x in [div_per_share, shares_m, net_income_m]):
        return {"valid": False, "description": "Invalid or negative input"}
    total_div = div_per_share * shares_m
    return {"valid": total_div <= net_income_m, "description": "Dividend coverage: dividends vs net income"}