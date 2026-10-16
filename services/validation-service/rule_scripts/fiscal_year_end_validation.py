import datetime

def process(fiscal_year_end):
    try:
        dt = datetime.datetime.strptime(str(fiscal_year_end), "%Y-%m-%d")
    except Exception:
        return {"valid": False, "description": "Invalid date format, expected YYYY-MM-DD"}
    today = datetime.date.today()
    if dt.date() < datetime.date(today.year - 5, 1, 1):
        return {"valid": False, "description": "Date is too far in the past"}
    return {"valid": True, "description": "Valid fiscal year end date"}