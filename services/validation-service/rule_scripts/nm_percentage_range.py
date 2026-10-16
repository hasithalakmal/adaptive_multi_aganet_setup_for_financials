def process(*args):
    nm=args[0] if args else None
    try:
        val=float(nm)
    except Exception:
        return{"valid":False,"description":"nm not a number"}
    if 0<=val<=1:
        return{"valid":True,"description":"valid"}
    return{"valid":False,"description":"nm out of range"}