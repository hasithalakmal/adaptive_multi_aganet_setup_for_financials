import pandas as pd

def process(reportyear, fiscalyearend):
    try:
        r = pd.to_datetime(reportyear, errors='raise')
        f = pd.to_datetime(fiscalyearend, errors='raise')
    except Exception:
        return {"valid": False, "description": "Invalid date format."}
    if f >= r:
        return {"valid": True, "description": "Fiscal year end is on or after report year end."}
    return {"valid": False, "description": "Fiscal year end must be on or after report year end."}
