import datetime

def process(*args):
    fiscal_year=args[0]
    current=datetime.datetime.now().year
    if isinstance(fiscal_year,int) and 1900<=fiscal_year<=current+1:
        return {"valid":True,"description":"Fiscal year is within acceptable range."}
    return {"valid":False,"description":f"Fiscal year {fiscal_year} must be between 1900 and {current+1}."}
