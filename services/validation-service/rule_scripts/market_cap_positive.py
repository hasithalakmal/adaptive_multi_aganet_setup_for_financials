def process(*args):
    market_cap_b_usd=args[0]
    try:
        val=float(market_cap_b_usd)
    except Exception:
        return {"valid":False,"description":"market_cap_b_usd is not numeric"}
    if val>0:
        return {"valid":True,"description":"market_cap_b_usd is positive"}
    else:
        return {"valid":False,"description":"market_cap_b_usd must be > 0"}