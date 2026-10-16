def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    netincome,sales,netmarginpct=args
    try:
        calc=netincome/sales if sales else None
    except Exception as e:
        return {"valid":False,"description":f"Error computing netmargin: {e}"}
    if calc is None:
        return {"valid":False,"description":"Sales is zero, cannot compute netmargin"}
    if abs(calc-netmarginpct)<=1e-6:
        return {"valid":True,"description":"Net margin consistent"}
    return {"valid":False,"description":f"Expected {calc:.6f}, got {netmarginpct}"}