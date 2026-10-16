def process(*args):
    if len(args)!=4:
        return {"valid":False,"description":"Expected 4 arguments"}
    op, inv, fin, cash = args
    try:
        op, inv, fin, cash = map(float, (op, inv, fin, cash))
    except Exception:
        return {"valid":False,"description":"All inputs must be numeric"}
    diff = op+inv+fin - cash
    if abs(diff) < 1e-6:
        return {"valid":True,"description":"Cash flow balances"}
    return {"valid":False,"description":f"Sum of cash flows ({op+inv+fin}) does not equal cash change ({cash})"}
