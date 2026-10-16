def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    a,b,c=args
    try:
        valid=abs(float(a)- (float(b)+float(c)))<1e-6
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    return {"valid":valid,"description":"total_assets equals total_liabilities + total_equity"}