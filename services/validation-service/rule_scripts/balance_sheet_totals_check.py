def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    a,b,c=args
    try:
        a=float(a);b=float(b);c=float(c)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    diff=abs(a-(b+c))
    tol=abs(a)*0.001+0.01  # 0.1% of assets or 0.01m USD
    if diff<=tol:
        return {"valid":True,"description":"Balance sheet totals match within tolerance"}
    return {"valid":False,"description":f"Assets ({a}) differ from Liabilities+Equity ({b+c}) by {diff:.2f}, exceeds tolerance {tol:.2f}"}