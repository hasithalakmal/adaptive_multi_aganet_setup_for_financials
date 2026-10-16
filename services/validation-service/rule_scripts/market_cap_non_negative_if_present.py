def process(*args):
    market_cap=args[0]
    if market_cap is None or market_cap=="":
        return {"valid":True,"description":""}
    try:
        val=float(market_cap)
    except Exception:
        return {"valid":False,"description":"Market cap is not a number"}
    if val<0:
        return {"valid":False,"description":"Market cap must be non-negative"}
    return {"valid":True,"description":""}
