def process(*args):
    if len(args)!=3:return{"valid":False,"description":"invalid number of arguments"}
    try:
        lt,st,total=args
        if not all(isinstance(x,(int,float)) for x in (lt,st,total)):
            return{"valid":False,"description":"all inputs must be numeric"}
        if lt+st<=total:
            return{"valid":True,"description":"debt sum within liabilities"}
        else:
            return{"valid":False,"description":"debt sum exceeds total liabilities"}
    except Exception as e:
        return{"valid":False,"description":str(e)}