def process(*args):
    grossmarginpct=args[0]
    try:
        val=float(grossmarginpct)
    except Exception:
        return{"valid":False,"description":"not a number"}
    if 0<=val<=100:
        return{"valid":True,"description":"in range"}
    return{"valid":False,"description":"outside 0-100"}
