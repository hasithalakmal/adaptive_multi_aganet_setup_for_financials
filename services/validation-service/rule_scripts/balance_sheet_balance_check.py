def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    a,b,c=args
    try:
        a=float(a);b=float(b);c=float(c)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    tol=1e-3
    diff=abs(a-(b+c))
    if diff<=tol:
        return {"valid":True,"description":"Balance sheet balances within tolerance"}
    return {"valid":False,"description":f"Assets ({a}) != Liabilities+Equity ({b}+{c}) diff={diff:.4f}"}