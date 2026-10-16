def process(*args):
    if len(args)!=11:
        return {"valid":False,"description":"incorrect number of fields"}
    for v in args:
        try:
            if float(v)<0:
                return {"valid":False,"description":"negative value found"}
        except Exception:
            return {"valid":False,"description":"non-numeric value"}
    return {"valid":True,"description":"all values are non-negative"}
