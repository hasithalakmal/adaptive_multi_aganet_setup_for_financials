def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    gross, net = args
    try:
        g=float(gross); n=float(net)
    except Exception:
        return {"valid":False,"description":"Values must be numeric"}
    ok = 0<=g<=100 and 0<=n<=100
    return {"valid":ok,"description":"Gross and net margins must be between 0 and 100"}