import re

def process(*args):
    reportyear, fiscalyearend = args
    if not isinstance(reportyear, (int, str)) or not isinstance(fiscalyearend, str):
        return {"valid": False, "description": "Invalid input types"}
    try:
        year = int(reportyear)
    except (ValueError, TypeError):
        return {"valid": False, "description": "reportyear is not a valid integer"}
    match = re.match(r'^(\d{4})(?:[-/](\d{2}))?$', str(fiscalyearend).strip())
    if not match:
        return {"valid": False, "description": "fiscalyearend is not a valid year or year/month"}
    fe_year = int(match.group(1))
    fe_month = int(match.group(2)) if match.group(2) else 12
    diff = fe_year - year
    if -1 <= diff <= 1 and (diff != 1 or fe_month >= 6):
        return {"valid": True, "description": "Valid fiscal year end"}
    return {"valid": False, "description": "Fiscal year end not near report year"}