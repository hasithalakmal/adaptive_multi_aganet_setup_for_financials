import datetime
def process(*args):
    year=args[0]
    try:
        y=int(year)
    except Exception:
        return {"valid":False,"description":"Year not an integer"}
    cur=datetime.datetime.now().year
    if 1900<=y<=cur:
        return {"valid":True,"description":"Year within range"}
    return {"valid":False,"description":f"Year {y} out of range 1900-{cur}"}