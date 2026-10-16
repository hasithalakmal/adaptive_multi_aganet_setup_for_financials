def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    dps, eps = args
    try:
        dps=float(dps); eps=float(eps)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if eps<=0:
        return {"valid":False,"description":"EPS must be >0"}
    dy=dps/eps
    if 0<=dy<=1:
        return {"valid":True,"description":"Dividend yield within 0-1"}
    return {"valid":False,"description":"Yield out of range"}