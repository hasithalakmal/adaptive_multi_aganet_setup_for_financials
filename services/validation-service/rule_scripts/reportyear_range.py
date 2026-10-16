import datetime

def process(*args):
    reportyear=args[0]
    try:
        yr=int(reportyear)
    except Exception:
        return {"valid":False,"description":"reportyear not an int"}
    cur=datetime.datetime.now().year
    if 1900<=yr<=cur:
        return {"valid":True,"description":"valid"}
    return {"valid":False,"description":f"year {yr} out of range 1900-{cur}"}