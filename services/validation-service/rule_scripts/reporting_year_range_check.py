import datetime

def process(*args):
    year = args[0] if args else None
    current = datetime.datetime.now().year
    valid = isinstance(year, int) and 1900 <= year <= current
    desc = "valid" if valid else f"reporting_year {year} out of range 1900-{current}"
    return {"valid": valid, "description": desc}
