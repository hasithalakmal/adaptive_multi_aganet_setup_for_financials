import datetime

def process(*args):
    year=args[0] if args else None
    now=datetime.datetime.now().year
    try:
        y=int(year)
    except Exception:
        return {"valid":False,"description":"Year is not an integer"}
    if 1900<=y<=now:
        return {"valid":True,"description":"Year is within valid range"}
    return {"valid":False,"description":f"Year {y} out of range 1900-{now}"}