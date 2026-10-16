def process(*args):
    if len(args)!=1:return{"valid":False,"description":"Missing ROE value"}
    roe=args[0]
    try:
        val=float(roe)
    except Exception:
        return{"valid":False,"description":"ROE not numeric"}
    if -100<=val<=100:
        return{"valid":True,"description":""}
    return{"valid":False,"description":"ROE out of range (-100% to 100%)"}