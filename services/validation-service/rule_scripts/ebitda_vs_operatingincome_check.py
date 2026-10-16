def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    ebitda, op = args
    try:
        e, o = float(ebitda), float(op)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if e>o:
        return {"valid":False,"description":"EBITDA exceeds Operating Income"}
    return {"valid":True,"description":"OK"}