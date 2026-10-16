import datetime

def process(*args):
    fy=args[0]
    try:
        fy=int(fy)
    except Exception:
        return {"valid":False,"description":"Fiscal year is not an integer"}
    current_year=datetime.datetime.now().year
    if 1900<=fy<=current_year:
        return {"valid":True,"description":"Fiscal year within valid range"}
    return {"valid":False,"description":f"Fiscal year {fy} out of range (1900-{current_year})"}