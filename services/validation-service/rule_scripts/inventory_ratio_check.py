def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    inv,total=args
    try:
        inv=float(inv); total=float(total)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if total==0:
        return {"valid":False,"description":"Total assets zero"}
    valid=inv<=total
    desc="Inventory within assets" if valid else "Inventory exceeds total assets"
    return {"valid":valid,"description":desc}