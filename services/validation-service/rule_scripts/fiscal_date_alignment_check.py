def process(*args):
    reportyear, fiscalyearend = args
    try:
        fy_year = int(str(fiscalyearend)[:4])
    except (ValueError, IndexError):
        return {"valid": False, "description": "Invalid fiscal year end date"}
    if fy_year in [int(reportyear), int(reportyear) - 1]:
        return {"valid": True, "description": "Fiscal year end aligns with report year"}
    return {"valid": False, "description": "Fiscal year end not in report year or prior year"}