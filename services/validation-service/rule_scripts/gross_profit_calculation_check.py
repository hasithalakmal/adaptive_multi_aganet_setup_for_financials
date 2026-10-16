def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    rev,cogs,gp=args
    try:
        rev=float(rev);cogs=float(cogs);gp=float(gp)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    expected=rev-cogs
    tol=abs(expected)*1e-4+1e-6
    if abs(gp-expected)<=tol:
        return {"valid":True,"description":"Gross profit matches"}
    return {"valid":False,"description":f"Gross profit {gp} differs from expected {expected}"}