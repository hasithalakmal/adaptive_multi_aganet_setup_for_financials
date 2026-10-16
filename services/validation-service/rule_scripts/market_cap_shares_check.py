def process(market_cap_b_usd, shares_basic_m):
    if not isinstance(market_cap_b_usd, (int, float)) or not isinstance(shares_basic_m, (int, float)):
        return {"valid": False, "description": "Invalid input types"}
    if shares_basic_m <= 0:
        return {"valid": False, "description": "Shares must be positive"}
    if market_cap_b_usd <= 0:
        return {"valid": True, "description": "Non-positive market cap ignored"}
    implied_price = (market_cap_b_usd * 1e9) / (shares_basic_m * 1e6)
    if implied_price < 0.01 or implied_price > 1e6:
        return {"valid": False, "description": f"Implied price {implied_price:.4f} is unrealistic"}
    return {"valid": True, "description": "Market cap consistent with shares"}