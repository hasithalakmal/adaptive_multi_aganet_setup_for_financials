import datetime

def process(*args):
    # expects fiscal_year_end as first argument (string in ISO format or datetime)
    fy = args[0] if args else None
    try:
        if isinstance(fy, str):
            fy_date = datetime.datetime.fromisoformat(fy).date()
        elif isinstance(fy, datetime.date):
            fy_date = fy
        else:
            raise ValueError
    except Exception:
        return {"valid": False, "description": "Invalid date format for fiscal_year_end"}
    today = datetime.date.today()
    if fy_date > today:
        return {"valid": False, "description": "fiscal_year_end cannot be in the future"}
    return {"valid": True, "description": "fiscal_year_end is valid"}