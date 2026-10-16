import re

def process(*args):
    tax_rate_pct=args[0]
    try:
        val=float(tax_rate_pct)
    except Exception:
        return{"valid":False,"description":"not a number"}
    if 0<=val<=100:
        return{"valid":True,"description":""}
    return{"valid":False,"description":"out of range"}
