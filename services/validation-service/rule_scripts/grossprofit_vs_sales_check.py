def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    grossprofit,sales=args
    try:
        gp=float(grossprofit)
        sl=float(sales)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if gp>sl:
        return {"valid":False,"description":"Gross profit exceeds sales"}
    return {"valid":True,"description":"Valid"}