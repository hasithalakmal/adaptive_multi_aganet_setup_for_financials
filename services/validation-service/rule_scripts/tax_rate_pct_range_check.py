def process(*args):
    tax_rate_pct=args[0]
    try:
        val=float(tax_rate_pct)
    except Exception:
        return {"valid":False,"description":"Invalid type"}
    if 0<=val<=100:
        return {"valid":True,"description":"Tax rate within range"}
    return {"valid":False,"description":"Tax rate out of range"}