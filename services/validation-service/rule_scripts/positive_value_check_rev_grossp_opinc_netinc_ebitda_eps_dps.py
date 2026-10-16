def process(*args):
    if len(args)!=7:
        return {"valid":False,"description":"incorrect number of arguments"}
    rev,grossp,opinc,netinc,ebitda,eps,dps=args
    for name,val in [("rev",rev),("grossp",grossp),("opinc",opinc),("netinc",netinc),("ebitda",ebitda),("eps",eps),("dps",dps)]:
        try:
            if float(val)<0:
                return {"valid":False,"description":f"{name} is negative"}
        except Exception:
            return {"valid":False,"description":f"{name} not numeric"}
    return {"valid":True,"description":"all values non‑negative"}