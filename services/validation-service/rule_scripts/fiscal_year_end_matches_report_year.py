def process(*args):
    fiscalyearend, reportyear = args
    try:
        fy_year = int(str(fiscalyearend).split('-')[0])
    except Exception:
        return {"valid": False, "description": "Invalid fiscal year end format"}
    try:
        r_year = int(reportyear)
    except Exception:
        return {"valid": False, "description": "Invalid report year format"}
    if fy_year == r_year:
        return {"valid": True, "description": "Fiscal year end matches report year"}
    else:
        return {"valid": False, "description": "Fiscal year end does not match report year"}
