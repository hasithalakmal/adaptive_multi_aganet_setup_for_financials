import datetime

def process(*args):
    fiscal_year_end=args[0]
    try:
        fy=datetime.datetime.strptime(str(fiscal_year_end),"%Y-%m-%d").date()
    except Exception:
        return {"valid":False,"description":"Invalid date format"}
    today=datetime.date.today()
    if fy>today:
        return {"valid":False,"description":"Fiscal year end is in the future"}
    return {"valid":True,"description":"Fiscal year end is valid"}
