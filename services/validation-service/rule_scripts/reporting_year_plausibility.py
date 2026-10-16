import datetime

def process(*args):
    val = args[0]
    try:
        year = int(val)
        current_year = datetime.datetime.now().year
        if 1990 <= year <= current_year + 1:
            return {"valid": True, "description": "Reporting year is within the valid range (1990 to %d)." % (current_year + 1)}
        return {"valid": False, "description": "Reporting year (%) is outside the valid range (1990 to %d)." % (year, current_year + 1)}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Reporting year must be an integer."}