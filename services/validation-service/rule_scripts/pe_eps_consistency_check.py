def process(*args):
    rev, eps, pe = args
    try:
        rev=float(rev); eps=float(eps); pe=float(pe)
    except Exception:
        return {"valid":False,"description":"non numeric"}
    if eps<=0:
        return {"valid":True,"description":"eps non positive, no check"}
    target=rev/eps
    if abs(target-pe)/max(target,1e-9)<0.05:
        return {"valid":True,"description":"pe consistent"}
    return {"valid":False,"description":"pe inconsistent"}
