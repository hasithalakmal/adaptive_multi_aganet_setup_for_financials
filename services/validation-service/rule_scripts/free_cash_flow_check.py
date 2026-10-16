def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    fcf, opcf, capex = args
    try:
        fcf=float(fcf); opcf=float(opcf); capex=float(capex)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    expected=opcf-capex
    tol=abs(expected)*0.01 if expected!=0 else 0.01
    if abs(fcf-expected)<=tol:
        return {"valid":True,"description":"FCF matches within tolerance"}
    else:
        return {"valid":False,"description":f"FCF {fcf} differs from expected {expected:.2f}"}