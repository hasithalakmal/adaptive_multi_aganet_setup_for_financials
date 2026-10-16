def process(*args):
    fx_rate_to_usd=args[0]
    try:
        rate=float(fx_rate_to_usd)
        valid=rate>0
    except Exception:
        valid=False
    return {"valid":valid,"description":"FX rate must be >0"}