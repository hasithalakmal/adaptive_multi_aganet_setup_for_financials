import datetime, re

def process(*args):
    fiscalyearend = args[0] if args else None
    valid = False
    desc = 'Invalid fiscal year end.'
    if isinstance(fiscalyearend, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", fiscalyearend):
        try:
            dt = datetime.datetime.strptime(fiscalyearend, "%Y-%m-%d").date()
            today = datetime.date.today()
            past_limit = today.replace(year=today.year-30)
            if past_limit <= dt <= today:
                valid = True
                desc = 'Fiscal year end is within the last 30 years.'
        except Exception:
            pass
    return {"valid": valid, "description": desc}
