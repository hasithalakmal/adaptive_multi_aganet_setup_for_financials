def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    roe, roa = args
    try:
        roe_f, roa_f = float(roe), float(roa)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    in_range = lambda x: -500<=x<=500
    if in_range(roe_f) and in_range(roa_f):
        return {"valid":True,"description":"ROE and ROA within range"}
    return {"valid":False,"description":"Value out of plausible range"}