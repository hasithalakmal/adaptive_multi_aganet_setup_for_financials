def process(*args):
    shares_diluted_m=args[0]
    valid= isinstance(shares_diluted_m,(int,float)) and shares_diluted_m>0
    return {"valid":valid,"description":"shares_diluted_m must be greater than zero."}