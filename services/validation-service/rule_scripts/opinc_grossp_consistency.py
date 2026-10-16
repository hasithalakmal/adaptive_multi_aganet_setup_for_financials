def process(*args):
    try:
        grossp=float(args[0])
        opinc=float(args[1])
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if opinc>grossp:
        return {"valid":False,"description":"Operating income exceeds gross profit"}
    return {"valid":True,"description":"Consistency OK"}
