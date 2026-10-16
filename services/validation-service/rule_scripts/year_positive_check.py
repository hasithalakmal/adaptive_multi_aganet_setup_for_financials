import datetime

def process(*args):
    year=args[0]
    try:
        y=int(year)
    except Exception:
        return {"valid":False,"description":"Year must be an integer"}
    if y<=0:
        return {"valid":False,"description":"Year must be positive"}
    if y>datetime.datetime.now().year:
        return {"valid":False,"description":"Year cannot be in the future"}
    return {"valid":True,"description":""}
