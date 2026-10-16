import re

def process(*args):
    gm=args[0]
    try:
        val=float(gm)
    except Exception:
        return{"valid":False,"description":"gm not numeric"}
    if 0<=val<=100:
        return{"valid":True,"description":""}
    return{"valid":False,"description":"gm out of range"}
