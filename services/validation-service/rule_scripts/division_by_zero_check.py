def process(*args):
    eps=args[0] if args else None
    try:
        zero=abs(float(eps))<1e-12
    except Exception:
        return {"valid":False,"description":"eps is not a number"}
    if zero:
        return {"valid":False,"description":"Denominator eps is zero"}
    return {"valid":True,"description":"Denominator eps is non-zero"}