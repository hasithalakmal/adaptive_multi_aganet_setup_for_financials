def process(*args):
    if len(args)!=1:return{"valid":False,"description":"missing turnover"}
    t=args[0]
    try:
        val=float(t)
    except Exception:
        return{"valid":False,"description":"turnover not numeric"}
    if val>0:
        return{"valid":True,"description":""}
    return{"valid":False,"description":"turnover not positive"}