def process(*args):
    if len(args)!=2:return{"valid":False,"description":"incorrect number of arguments"}
    ebitda,operatingincome=args
    try:ebitda=float(ebitda);operatingincome=float(operatingincome)
    except Exception as e:return{"valid":False,"description":"non numeric input"}
    return{"valid":ebitda<=operatingincome,"description":"" if ebitda<=operatingincome else "EBITDA exceeds operating income"}
