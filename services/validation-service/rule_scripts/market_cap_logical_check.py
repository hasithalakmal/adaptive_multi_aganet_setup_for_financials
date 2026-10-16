def process(market_cap_usd_m):
    if market_cap_usd_m is None:
        return {"valid": True, "description": "market_cap_usd_m is empty"}
    if not isinstance(market_cap_usd_m,(int,float)):
        return {"valid": False, "description": "market_cap_usd_m must be a number"}
    if market_cap_usd_m<=0:
        return {"valid": False, "description": "market_cap_usd_m must be positive"}
    if market_cap_usd_m>=10_000_000:
        return {"valid": False, "description": "market_cap_usd_m exceeds 10 trillion USD"}
    return {"valid": True, "description": "market_cap_usd_m is valid"}