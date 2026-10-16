import datetime

def process(*args):
    # expect fiscalyearend, reportyear as date strings (YYYY-MM-DD or YYYY)
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    fiscalyearend, reportyear = args
    try:
        fy = datetime.datetime.strptime(str(fiscalyearend)[:10],"%Y-%m-%d")
    except Exception:
        try:
            fy = datetime.datetime.strptime(str(fiscalyearend),"%Y")
        except Exception:
            return {"valid":False,"description":"Invalid fiscalyearend format"}
    try:
        ry = datetime.datetime.strptime(str(reportyear)[:10],"%Y-%m-%d")
    except Exception:
        try:
            ry = datetime.datetime.strptime(str(reportyear),"%Y")
        except Exception:
            return {"valid":False,"description":"Invalid reportyear format"}
    valid = fy > ry
    desc = "Fiscal year end is after report year" if valid else "Fiscal year end must be after report year"
    return {"valid":valid,"description":desc}
