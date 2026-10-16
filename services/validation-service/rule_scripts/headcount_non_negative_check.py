def process(*args):
    headcount=args[0]
    try:
        val=float(headcount)
    except Exception:
        return {"valid":False,"description":"Headcount not numeric"}
    if val<0:
        return {"valid":False,"description":"Headcount negative"}
    return {"valid":True,"description":"Headcount non-negative"}
