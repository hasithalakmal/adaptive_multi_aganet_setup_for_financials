def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"expected 2 arguments"}
    op, gp = args
    try:
        op_val = float(op)
        gp_val = float(gp)
    except Exception:
        return {"valid":False,"description":"non-numeric inputs"}
    if op_val<=gp_val:
        return {"valid":True,"description":"operatingincome within grossprofit"}
    return {"valid":False,"description":"operatingincome exceeds grossprofit"}