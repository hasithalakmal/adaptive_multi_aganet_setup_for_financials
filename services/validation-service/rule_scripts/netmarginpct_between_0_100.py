def process(*args):
    netmarginpct=args[0]
    try:
        val=float(netmarginpct)
    except Exception:
        return{"valid":False,"description":"netmarginpct is not a number"}
    if 0<=val<=100:
        return{"valid":True,"description":"netmarginpct is within 0-100"}
    return{"valid":False,"description":"netmarginpct out of range"}