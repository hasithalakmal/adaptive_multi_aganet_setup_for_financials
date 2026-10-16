def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    pretax, tax, net = args
    try:
        pretax=float(pretax); tax=float(tax); net=float(net)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    expected=pretax-tax
    if abs(expected-net)<1e-6:
        return {"valid":True,"description":"Net income matches calculation"}
    return {"valid":False,"description":f"Expected {expected}, got {net}"}