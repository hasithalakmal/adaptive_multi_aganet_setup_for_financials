def process(*args):
    try:
        fx = float(args[0])
    except Exception:
        return {"valid":False,"description":"Invalid input"}
    if fx>0:
        return {"valid":True,"description":"fx_rate_to_usd is positive"}
    return {"valid":False,"description":"fx_rate_to_usd must be greater than zero"}