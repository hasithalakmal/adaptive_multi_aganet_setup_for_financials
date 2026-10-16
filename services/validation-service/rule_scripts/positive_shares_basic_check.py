def process(*args):
    shares_basic_m=args[0]
    try:
        val=float(shares_basic_m)
    except Exception:
        return{"valid":False,"description":"invalid number"}
    if val>0:
        return{"valid":True,"description":""}
    return{"valid":False,"description":"must be greater than zero"}