def process(*args):
    eps_basic=args[0]
    try:
        val=float(eps_basic)
    except Exception:
        return {"valid":False,"description":"eps_basic not a number"}
    if val>0:
        return {"valid":True,"description":"valid"}
    else:
        return {"valid":False,"description":"eps_basic must be positive"}
