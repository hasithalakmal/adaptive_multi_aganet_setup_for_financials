def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments: pe, eps"}
    pe, eps = args
    try:
        pe_val=float(pe)
        eps_val=float(eps)
    except Exception:
        return {"valid":False,"description":"pe and eps must be numeric"}
    if eps_val!=0 and pe_val<=0:
        return {"valid":False,"description":"PE must be positive when EPS is non-zero"}
    return {"valid":True,"description":"Valid"}