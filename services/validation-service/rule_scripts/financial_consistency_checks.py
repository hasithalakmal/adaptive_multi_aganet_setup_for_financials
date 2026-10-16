def process(*args):
    rev,grossp,opinc,netinc,ebitda=args
    try:
        vals=[float(x) for x in (rev,grossp,opinc,netinc,ebitda)]
    except Exception:
        return{"valid":False,"description":"non-numeric values"}
    if vals[0] < vals[1] or vals[1] < vals[2] or vals[2] < vals[3] or vals[3] < vals[4]:
        return{"valid":False,"description":"hierarchy violated"}
    return{"valid":True,"description":"all good"}