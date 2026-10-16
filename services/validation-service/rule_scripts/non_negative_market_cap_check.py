def process(*args):
    market_cap= args[0] if args else None
    if market_cap is None:
        return {"valid":False,"description":"Missing market_cap_b_usd"}
    try:
        val=float(market_cap)
    except (ValueError,TypeError):
        return {"valid":False,"description":"market_cap_b_usd must be a number"}
    if val<0:
        return {"valid":False,"description":"market_cap_b_usd must be non-negative"}
    return {"valid":True,"description":"market_cap_b_usd is non-negative"}
