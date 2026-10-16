def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments: ebitda, operatingincome"}
    ebitda, operatingincome = args
    try:
        e = float(ebitda)
        o = float(operatingincome)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if e>=o:
        return {"valid":True,"description":"EBITDA is >= Operating Income"}
    return {"valid":False,"description":"EBITDA is less than Operating Income"}