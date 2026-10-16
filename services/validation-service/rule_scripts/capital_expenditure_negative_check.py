def process(*args):
    if len(args)!=1:
        return {"valid":False,"description":"incorrect number of arguments"}
    cap=args[0]
    try:
        val=float(cap)
    except Exception:
        return {"valid":False,"description":"capital_expenditure must be numeric"}
    if val<=0:
        return {"valid":True,"description":"capital_expenditure is non-positive"}
    return {"valid":False,"description":"capital_expenditure must be non-positive"}