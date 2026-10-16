def process(*args):
    gm, om, nm = args
    for v in (gm, om, nm):
        try:
            val=float(v)
        except Exception:
            return{"valid":False,"description":"non-numeric value"}
        if not 0<=val<=100:
            return{"valid":False,"description":"value out of range"}
    return{"valid":True,"description":"all values within 0-100"}