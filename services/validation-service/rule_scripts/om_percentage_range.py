def process(*args):
    om=args[0]
    try:
        val=float(om)
    except Exception:
        return{"valid":False,"description":"OM must be numeric"}
    if 0<=val<=1:
        return{"valid":True,"description":"OM is within range"}
    else:
        return{"valid":False,"description":"OM out of range (0-1)"}
