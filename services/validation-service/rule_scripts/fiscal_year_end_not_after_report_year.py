import datetime

def process(*args):
    fiscal, report = args
    try:
        f = datetime.datetime.strptime(fiscal, "%Y-%m-%d")
        r = datetime.datetime.strptime(report, "%Y-%m-%d")
    except Exception:
        return {"valid": False, "description": "Invalid date format. Expected YYYY-MM-DD."}
    if f <= r:
        return {"valid": True, "description": "Fiscal year end is on or before report year end."}
    return {"valid": False, "description": "Fiscal year end is after report year end."}
