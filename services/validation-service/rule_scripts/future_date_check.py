import datetime

def process(*args):
    # args: fiscalyearend (string in ISO format or datetime)
    if not args:
        return {"valid":False,"description":"Missing fiscalyearend"}
    val=args[0]
    # Try to parse ISO date string
    if isinstance(val,str):
        try:
            fiscal=datetime.datetime.fromisoformat(val).date()
        except Exception:
            return {"valid":False,"description":"Invalid date format"}
    elif isinstance(val,datetime.date):
        fiscal=val
    else:
        return {"valid":False,"description":"Unsupported type"}
    today=datetime.date.today()
    if fiscal>today:
        return {"valid":False,"description":"Fiscal year end is in the future"}
    return {"valid":True,"description":"Fiscal year end is valid"}
