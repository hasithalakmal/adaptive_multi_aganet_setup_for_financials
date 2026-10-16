def process(*args):
    shares_outstanding_m=args[0]
    try:
        val=float(shares_outstanding_m)
    except Exception:
        return{"valid":False,"description":"not a number"}
    if val>0:
        return{"valid":True,"description":""}
    else:
        return{"valid":False,"description":"not positive"}