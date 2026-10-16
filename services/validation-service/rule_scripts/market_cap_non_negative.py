def process(market_cap_usd_m):
    valid = market_cap_usd_m is not None and market_cap_usd_m >= 0
    description = "Market cap is non-negative" if valid else "Market cap must be non-negative"
    return {"valid": valid, "description": description}