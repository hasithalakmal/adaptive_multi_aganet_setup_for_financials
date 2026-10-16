def process(*args):
    try:
        om=args[0]
        val=float(om)
        if 0<=val<=100:
            return {"valid":True,"description":"Operating margin within 0-100%"}
        else:
            return {"valid":False,"description":"Operating margin out of range (0-100%)"}
    except Exception:
        return {"valid":False,"description":"Operating margin not a number"}