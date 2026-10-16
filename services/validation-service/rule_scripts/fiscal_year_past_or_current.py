import datetime

def process(*args):
    fiscal_year=args[0]
    try:
        yr=int(fiscal_year)
    except Exception:
        return {"valid":False,"description":"Fiscal year not an integer"}
    now=datetime.datetime.now().year
    if yr>now:
        return {"valid":False,"description":"Fiscal year in the future"}
    if now-yr>10:
        return {"valid":False,"description":"Fiscal year older than 10 years"}
    return {"valid":True,"description":"Fiscal year valid"}
