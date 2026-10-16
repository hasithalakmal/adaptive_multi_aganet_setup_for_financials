def process(*args):
    ps_ratio=args[0]
    try:
        val=float(ps_ratio)
        return {"valid":val>0,"description":f"ps_ratio={'valid' if val>0 else 'invalid'}"}
    except Exception:
        return {"valid":False,"description":"ps_ratio not a number"}
