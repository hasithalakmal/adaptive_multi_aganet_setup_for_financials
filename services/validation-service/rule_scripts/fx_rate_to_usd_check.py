def process(*args):
    fx_rate_to_usd=args[0]
    try:
        value=float(fx_rate_to_usd)
    except Exception:
        return {"valid":False,"description":"fx_rate_to_usd not numeric"}
    if value==0:
        return {"valid":False,"description":"fx_rate_to_usd must be non-zero"}
    return {"valid":True,"description":"fx_rate_to_usd is valid"}
