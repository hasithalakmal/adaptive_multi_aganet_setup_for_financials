def process(*args):
    if len(args)!=4:return{"valid":False,"description":"incorrect number of arguments"}
    s,t,o,total=args
    try:
        s=float(s);t=float(t);o=float(o);total=float(total)
    except Exception:
        return{"valid":False,"description":"non-numeric values"}
    calc=s+t+o
    if abs(calc-total)<1e-6:
        return{"valid":True,"description":"total_current_liabilities matches sum"}
    else:
        return{"valid":False,"description":"total_current_liabilities does not match sum"}