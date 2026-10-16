def process(*args):
    pe=args[0]
    try:
        val=float(pe)
    except Exception:
        return{"valid":False,"description":"PE must be numeric"}
    if val>0:
        return{"valid":True,"description":""}
    return{"valid":False,"description":"PE must be > 0"}