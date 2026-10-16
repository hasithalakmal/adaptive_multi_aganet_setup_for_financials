def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    netinc,opinc=args
    try:
        net=float(netinc)
        op=float(opinc)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if net<=op:
        return {"valid":True,"description":"Net income is less than or equal to operating income"}
    return {"valid":False,"description":"Net income exceeds operating income"}