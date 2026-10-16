def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    ebitda, opinc = args
    try:
        e = float(ebitda)
        o = float(opinc)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if e>=o:
        return {"valid":True,"description":"EBITDA >= Operating Income"}
    return {"valid":False,"description":"EBITDA less than Operating Income"}