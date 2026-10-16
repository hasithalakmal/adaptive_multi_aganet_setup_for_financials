def process(*args):
    reporting_period=args[0]
    import re
    m=re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", reporting_period)
    if m:
        return {"valid":True,"description":""}
    return {"valid":False,"description":"Reporting period must be in YYYY-MM format and represent a valid calendar month."}
