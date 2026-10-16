def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"expected 3 args"}
    netincome,sales,netmarginpct=args
    try:
        calc=netincome/sales if sales else None
    except Exception:
        return {"valid":False,"description":"invalid numeric values"}
    if calc is None:
        return {"valid":False,"description":"sales cannot be zero"}
    if abs(calc-netmarginpct)<=1e-6:
        return {"valid":True,"description":"netmarginpct matches calculation"}
    return {"valid":False,"description":f"expected {calc:.6f}, got {netmarginpct}"}