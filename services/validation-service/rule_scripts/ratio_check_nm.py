def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments: netinc, rev"}
    netinc, rev = args
    try:
        netinc=float(netinc); rev=float(rev)
    except Exception:
        return {"valid":False,"description":"Arguments must be numeric"}
    if rev==0:
        return {"valid":False,"description":"rev cannot be zero"}
    # nm should equal netinc/rev; since nm not provided, we just validate the ratio can be computed
    return {"valid":True,"description":f"nm = {netinc/ rev:.6g}"}