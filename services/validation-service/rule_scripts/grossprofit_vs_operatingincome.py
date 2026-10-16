def process(*args):
    if len(args)!=2:return{"valid":False,"description":"Invalid input"}
    gp,oi=args
    try:gp=float(gp);oi=float(oi)
    except: return{"valid":False,"description":"Inputs must be numbers"}
    if gp>=oi:return{"valid":True,"description":"Gross profit >= operating income"}
    return{"valid":False,"description":"Gross profit < operating income"}