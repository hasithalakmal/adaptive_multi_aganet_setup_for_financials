def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    a,b,c=args
    try:
        a=float(a);b=float(b);c=float(c)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if abs(a-(b+c))<1e-6:
        return {"valid":True,"description":"Assets equal liabilities plus equity"}
    return {"valid":False,"description":"Assets do not match liabilities+equity"}