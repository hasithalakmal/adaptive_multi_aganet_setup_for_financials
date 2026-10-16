import datetime

def process(*args):
    year=args[0]
    try:
        y=int(year)
    except Exception:
        return {"valid":False,"description":"reporting_year must be an integer"}
    cur=datetime.datetime.now().year
    if 1900<=y<=cur:
        return {"valid":True,"description":"reporting_year is within the valid range"}
    return {"valid":False,"description":f"reporting_year {y} out of range (1900-{cur})"}