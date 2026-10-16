def process(*args):
    dps, eps = args
    try:
        dps_val = float(dps)
        eps_val = float(eps)
    except Exception:
        return {"valid":False,"description":"Non-numeric inputs"}
    if eps_val<=0:
        return {"valid":False,"description":"EPS must be positive"}
    if dps_val<=1.5*eps_val:
        return {"valid":True,"description":"Dividend per share within acceptable range"}
    return {"valid":False,"description":"Dividend per share exceeds 1.5× EPS"}