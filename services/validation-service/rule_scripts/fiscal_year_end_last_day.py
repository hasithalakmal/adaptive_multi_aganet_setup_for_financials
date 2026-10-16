import datetime
import calendar

def process(*args):
    fiscal_year_end=args[0]
    try:
        y,m,d=map(int,fiscal_year_end.split('-'))
        last=calendar.monthrange(y,m)[1]
        if d==last:
            return {"valid":True,"description":""}
        else:
            return {"valid":False,"description":"Not last day of month"}
    except Exception:
        return {"valid":False,"description":"Invalid date format"}
