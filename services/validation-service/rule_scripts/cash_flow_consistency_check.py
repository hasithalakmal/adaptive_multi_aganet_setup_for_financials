def process(*args):
    if len(args)!=4:
        return {"valid":False,"description":"Expected 4 arguments"}
    net, op, inv, fin=args
    try:
        net=float(net); op=float(op); inv=float(inv); fin=float(fin)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    valid=abs(net-(op+inv+fin))<1e-6
    desc="Consistent" if valid else "Inconsistent cash flow totals"
    return {"valid":valid,"description":desc}