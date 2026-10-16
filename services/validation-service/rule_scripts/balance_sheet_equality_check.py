def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Incorrect number of arguments"}
    a,l,e=args
    try:
        a=float(a);l=float(l);e=float(e)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if abs((l+e)-a)<1e-6:
        return {"valid":True,"description":"Assets equal liabilities plus equity"}
    return {"valid":False,"description":"Assets do not equal liabilities plus equity"}
