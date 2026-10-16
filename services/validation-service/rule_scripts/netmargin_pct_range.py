def process(*args):
    if len(args)!=1:return{"valid":False,"description":"Invalid number of arguments"}
    val=args[0]
    try:
        num=float(val)
    except Exception:
        return{"valid":False,"description":"netmarginpct is not numeric"}
    if 0<=num<=100:
        return{"valid":True,"description":"netmarginpct within range"}
    return{"valid":False,"description":"netmarginpct out of range (0-100)"}