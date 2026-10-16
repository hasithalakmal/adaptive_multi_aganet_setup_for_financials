def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments: grossp, rev"}
    grossp, rev=args
    try:
        grossp=float(grossp); rev=float(rev)
    except Exception:
        return {"valid":False,"description":"Arguments must be numeric"}
    if rev==0:
        return {"valid":False,"description":"rev cannot be zero (division by zero)"}
    # gm should equal grossp/rev; since gm not provided, we just ensure the operation is possible
    return {"valid":True,"description":"gm = grossp/rev is computable"}