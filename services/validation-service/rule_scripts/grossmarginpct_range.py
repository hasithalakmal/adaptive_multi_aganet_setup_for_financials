def process(*args):
    gm=args[0] if args else None
    try:
        val=float(gm)
    except Exception:
        return{"valid":False,"description":"grossmarginpct not a number"}
    if 0<=val<=100:
        return{"valid":True,"description":""}
    return{"valid":False,"description":"grossmarginpct outside 0-100 range"}