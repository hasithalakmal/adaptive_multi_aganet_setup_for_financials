def process(*args):
    netmarginpct=args[0]
    try:
        val=float(netmarginpct)
    except Exception:
        return {"valid":False,"description":"netmarginpct not a number"}
    if 0<=val<=100:
        return {"valid":True,"description":""}
    else:
        return {"valid":False,"description":"netmarginpct out of range 0-100"}
