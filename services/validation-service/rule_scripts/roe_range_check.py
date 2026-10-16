def process(*args):
    roe=args[0]
    try:
        v=float(roe)
    except Exception:
        return {"valid":False,"description":"ROE not a number"}
    if -1<=v<=5:
        return {"valid":True,"description":"ROE within realistic bounds"}
    return {"valid":False,"description":"ROE out of realistic bounds"}