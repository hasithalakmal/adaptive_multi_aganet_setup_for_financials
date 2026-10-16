def process(*args):
    reporting_period=args[0]
    try:
        year=int(reporting_period)
        if 1900<=year<=2100 and len(str(year))==4:
            return {"valid":True,"description":""}
    except Exception:
        pass
    return {"valid":False,"description":"Reporting period must be a 4-digit year between 1900 and 2100."}