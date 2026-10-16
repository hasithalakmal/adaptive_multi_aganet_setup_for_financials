import datetime

def process(*args):
    year = args[0] if args else None
    now = datetime.datetime.now().year
    valid = isinstance(year, int) and 1900 <= year <= now
    return {"valid": valid, "description": f"reporting_year {'is' if valid else 'is not'} between 1900 and {now}"}
