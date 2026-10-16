def process(market_cap_usd_m, shares_outstanding_m):
    if not isinstance(market_cap_usd_m, (int, float)) or not isinstance(shares_outstanding_m, (int, float)):
        return {"valid": False, "description": "Inputs must be numeric."}
    if shares_outstanding_m <= 0:
        return {"valid": False, "description": "shares_outstanding_m must be positive."}
    stock_price = market_cap_usd_m / shares_outstanding_m
    if stock_price <= 0:
        return {"valid": False, "description": "Implied stock price must be positive."}
    return {"valid": True, "description": f"Market cap consistent with positive stock price: {stock_price:.2f}"}
