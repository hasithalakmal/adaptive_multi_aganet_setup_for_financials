import re

def process(*args):
    fiscalyearend, reportyear = args
    # Expect format DD-MM-YYYY
    m = re.match(r"^(\d{2})-(\d{2})-(\d{4})$", fiscalyearend or "")
    if not m:
        return {"valid": False, "description": "fiscalyearend not in DD-MM-YYYY"}
    day, month, year = m.groups()
    if day != "31" or month != "12":
        return {"valid": False, "description": "fiscalyearend must be 31-12"}
    if str(reportyear) != year:
        return {"valid": False, "description": "reportyear does not match fiscalyearend"}
    return {"valid": True, "description": ""}
