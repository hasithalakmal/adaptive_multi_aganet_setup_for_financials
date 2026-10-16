def process(rev, opinc):
    try:
        rev=float(rev);opinc=float(opinc)
    except Exception:
        return{"valid":False,"description":"Inputs must be numeric"}
    if opinc>rev:
        return{"valid":False,"description":"Operating income exceeds revenue"}
    return{"valid":True,"description":"Valid"}