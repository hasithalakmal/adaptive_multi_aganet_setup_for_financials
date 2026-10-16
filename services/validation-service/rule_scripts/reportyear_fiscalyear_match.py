import re

def process(*args):
    reportyear, fiscalyearend = args
    try:
        fy_year = int(re.search(r"(\d{4})", fiscalyearend).group(1))
    except Exception:
        return {"valid": False, "description": "fiscalyearend format invalid"}
    try:
        rpt_year = int(reportyear)
    except Exception:
        return {"valid": False, "description": "reportyear format invalid"}
    if fy_year == rpt_year:
        return {"valid": True, "description": "Fiscal year matches report year"}
    return {"valid": False, "description": "Fiscal year does not match report year"}
