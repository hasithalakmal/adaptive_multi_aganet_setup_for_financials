def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments: grossp, rev"}
    grossp, rev = args
    try:
        g = float(grossp)
        r = float(rev)
    except Exception:
        return {"valid":False,"description":"Arguments must be numeric"}
    if g<=r:
        return {"valid":True,"description":"Gross profit is less than or equal to revenue"}
    return {"valid":False,"description":"Gross profit exceeds revenue"}