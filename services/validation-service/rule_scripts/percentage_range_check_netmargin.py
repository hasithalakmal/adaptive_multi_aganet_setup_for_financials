def process(*args):
    try:
        val=float(args[0])
    except Exception:
        return {"valid":False,"description":"not a number"}
    if 0<=val<=100:
        return {"valid":True,"description":"in range"}
    return {"valid":False,"description":"out of range"}