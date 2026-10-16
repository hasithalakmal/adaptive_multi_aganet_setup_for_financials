def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    payout,dps,eps=args
    try:
        payout=float(payout);dps=float(dps);eps=float(eps)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if eps==0:
        return {"valid":False,"description":"EPS is zero, division undefined"}
    expected=dps/eps
    tol=1e-6
    if abs(payout-expected)<=tol:
        return {"valid":True,"description":"Payout matches DPS/EPS within tolerance"}
    else:
        return {"valid":False,"description":f"Payout {payout} != DPS/EPS {expected:.6f}"}