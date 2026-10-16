def process(*args):
    if len(args)!=1:
        return {"valid":False,"description":"Expected one argument"}
    tax_rate=args[0]
    if isinstance(tax_rate,(int,float)):
        if 0<=tax_rate<=1:
            return {"valid":True,"description":"Valid tax rate"}
        else:
            return {"valid":False,"description":"Tax rate must be between 0 and 1"}
    else:
        return {"valid":False,"description":"Tax rate must be numeric"}