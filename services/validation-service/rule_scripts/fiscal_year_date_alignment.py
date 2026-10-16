def process(*args):
    reportyear, fiscalyearend = args
    if reportyear is None or fiscalyearend in (None, ''):
        return {"valid": True, "description": "Input missing; validation skipped."}
    try:
        calendar_year = int(str(fiscalyearend).split('-')[0])
        report_year = int(str(reportyear).split('-')[0]) if not isinstance(reportyear, int) else reportyear
    except (ValueError, IndexError, TypeError):
        return {"valid": False, "description": "Could not parse fiscal year end or report year."}
    diff = abs(calendar_year - report_year)
    valid = diff <= 1
    return {"valid": valid, "description": ("Calendar year consistent with report year." if valid else f"Calendar year {calendar_year} inconsistent with report year {report_year}.")}
