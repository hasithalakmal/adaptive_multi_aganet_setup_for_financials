def process(*args):
    if len(args)!=2:return{"valid":False,"description":"Expected 2 arguments"}
    try:sales=float(args[0]);grossprofit=float(args[1])
    except Exception:e:return{"valid":False,"description":"Non-numeric input"}
    if sales>=grossprofit:return{"valid":True,"description":"Sales >= gross profit"}
    else:return{"valid":False,"description":"Sales less than gross profit"}