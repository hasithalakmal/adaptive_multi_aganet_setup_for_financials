def process(*args):
    try:
        opinc, grossp = map(float, args[:2])
    except Exception:
        return {"valid":False,"description":"Invalid numeric inputs"}
    if opinc <= grossp:
        return {"valid":True,"description":"Operating income is within gross profit"}
    return {"valid":False,"description":"Operating income exceeds gross profit"}