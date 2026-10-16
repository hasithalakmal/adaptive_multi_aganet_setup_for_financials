import datetime

def process(*args):
    # Expect fiscalyearend as a string in ISO format (YYYY-MM-DD) or a datetime/date
    fiscalyearend = args[0] if args else None
    try:
        if isinstance(fiscalyearend, (datetime.date, datetime.datetime)):
            dt = fiscalyearend
        else:
            dt = datetime.datetime.strptime(str(fiscalyearend), "%Y-%m-%d").date()
        valid = dt <= datetime.date.today()
        desc = "Fiscal year end is not in the future." if valid else "Fiscal year end cannot be later than today."
    except Exception:
        valid = False
        desc = "Invalid date format for fiscalyearend. Expected YYYY-MM-DD."
    return {"valid": valid, "description": desc}