def process(*args):
    try:
        netmarginpct=float(args[0])
    except Exception:
        return {"valid":False,"description":"netmarginpct not numeric"}
    if 0<=netmarginpct<=100:
        return {"valid":True,"description":""}
    return {"valid":False,"description":"netmarginpct out of range"}
