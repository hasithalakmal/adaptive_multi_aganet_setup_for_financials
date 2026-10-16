import re
import pandas as pd

def process(*args):
    ca,ta,cl,tl=args[:4]
    try:
        ca=float(ca);ta=float(ta);cl=float(cl);tl=float(tl)
    except Exception:
        return {"valid":False,"description":"Fields must be numeric"}
    if ca>ta or cl>tl:
        return {"valid":False,"description":"Component exceeds total"}
    return {"valid":True,"description":"Valid"}
