import datetime

def process(*args):
    year=args[0]
    try:
        y=int(year)
    except Exception:
        return{"valid":False,"description":"Year must be an integer"}
    now=datetime.datetime.now().year
    if 1900<=y<=now:
        return{"valid":True,"description":""}
    return{"valid":False,"description":"Year must be between 1900 and %d"%now}}