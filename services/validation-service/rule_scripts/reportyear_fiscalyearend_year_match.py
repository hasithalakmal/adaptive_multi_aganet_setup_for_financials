def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Incorrect number of arguments"}
    reportyear, fiscalyearend=args
    try:
        fy_year=int(fiscalyearend.split("-")[0])
    except Exception:
        return {"valid":False,"description":"Fiscal year end format invalid"}
    try:
        ry=int(reportyear)
    except Exception:
        return {"valid":False,"description":"Report year format invalid"}
    if ry==fy_year:
        return {"valid":True,"description":"Fiscal year matches report year"}
    return {"valid":False,"description":"Fiscal year does not match report year"}