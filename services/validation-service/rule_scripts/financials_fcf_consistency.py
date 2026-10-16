def process(*args):
    op, inv, fcf = args
    try:
        op_val=float(op)
        inv_val=float(inv)
        fcf_val=float(fcf)
    except Exception:
        return {"valid":False,"description":"non numeric input"}
    diff=abs((op_val+inv_val)-fcf_val)
    if diff<1e-6:
        return {"valid":True,"description":"FCF consistent"}
    return {"valid":False,"description":"FCF inconsistent, expected %.2f got %.2f"%((op_val+inv_val),fcf_val)}