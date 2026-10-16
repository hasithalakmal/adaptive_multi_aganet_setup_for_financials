def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    a,b,c=args
    try:
        a=float(a);b=float(b);c=float(c)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    diff=abs(a-(b+c))
    tol=1e-6*max(abs(a),abs(b+c),1)
    if diff<=tol:
        return {"valid":True,"description":"Balance sheet identity holds"}
    return {"valid":False,"description":f"Assets ({a}) != Liabilities+Equity ({b+c})"}