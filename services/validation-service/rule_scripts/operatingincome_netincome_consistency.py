import re

def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Incorrect number of arguments"}
    operatingincome, netincome=args
    try:
        op=float(operatingincome)
        net=float(netincome)
    except Exception:
        return {"valid":False,"description":"Non-numeric values"}
    if net>op:
        return {"valid":False,"description":"netincome exceeds operatingincome"}
    return {"valid":True,"description":"netincome does not exceed operatingincome"}
