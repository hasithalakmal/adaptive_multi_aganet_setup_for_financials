def process(*args):
    try:
        netmarginpct=float(args[0])
    except Exception:
        return {"valid":False,"description":"Not a number"}
    if 0<=netmarginpct<=100:
        return {"valid":True,"description":""}
    return {"valid":False,"description":"out of range"}
