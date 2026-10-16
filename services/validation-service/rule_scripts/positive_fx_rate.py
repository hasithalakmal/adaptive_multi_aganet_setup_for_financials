def process(*args):
    fx_rate_to_usd=args[0]
    try:
        val=float(fx_rate_to_usd)
        if val>0:
            return {"valid":True,"description":"FX rate is positive."}
        else:
            return {"valid":False,"description":"FX rate must be greater than zero."}
    except Exception:
        return {"valid":False,"description":"FX rate must be a numeric value."}
