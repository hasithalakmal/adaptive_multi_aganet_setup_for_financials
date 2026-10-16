def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    grossprofit,sales,grossmarginpct=args
    try:
        gp=float(grossprofit); s=float(sales); gm=float(grossmarginpct)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if s==0:
        return {"valid":False,"description":"Sales cannot be zero"}
    calc=gp/s
    tolerance=0.01
    if abs(calc-gm)<=tolerance:
        return {"valid":True,"description":"Gross margin matches"}
    return {"valid":False,"description":f"Expected {calc:.4f}, got {gm:.4f}"}