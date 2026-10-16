def process(*args):
    rev, grossp, opinc, netinc = args
    try:
        rev=float(rev); grossp=float(grossp); opinc=float(opinc); netinc=float(netinc)
    except Exception:
        return {"valid":False,"description":"non numeric value"}
    if grossp>rev:
        return {"valid":False,"description":"grossp exceeds rev"}
    if opinc>grossp:
        return {"valid":False,"description":"opinc exceeds grossp"}
    if netinc>opinc:
        return {"valid":False,"description":"netinc exceeds opinc"}
    return {"valid":True,"description":"all good"}