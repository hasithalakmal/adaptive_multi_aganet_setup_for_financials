def process(*args):
    if len(args)!=4:
        return {"valid":False,"description":"Expected 4 arguments"}
    gp,sga,rd,op=args
    try:
        gp=float(gp);sga=float(sga);rd=float(rd);op=float(op)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    expected=gp-sga-rd
    tol=abs(expected)*1e-4+1e-6
    valid=abs(op-expected)<=tol
    desc="operating_income matches" if valid else f"operating_income {op}!= expected {expected:.4f}"
    return {"valid":valid,"description":desc}