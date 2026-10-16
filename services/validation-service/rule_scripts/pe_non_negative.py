def process(*args):
    pe=args[0]
    if pe is None:
        return {"valid":True,"description":"PE is null, considered valid."}
    try:
        val=float(pe)
    except Exception:
        return {"valid":False,"description":"PE is not a number."}
    if val<0:
        return {"valid":False,"description":"PE is negative."}
    return {"valid":True,"description":"PE is non-negative."}