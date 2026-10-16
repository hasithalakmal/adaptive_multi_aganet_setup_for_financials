import re

def process(*args):
    reporting_period = args[0] if args else None
    pattern = r'^(\d{4})-(0[1-9]|1[0-2])$|^(\d{4})-Q[1-4]$'
    valid = isinstance(reporting_period, str) and re.fullmatch(pattern, reporting_period) is not None
    desc = 'Valid reporting period' if valid else 'Invalid format, expected YYYY-MM or YYYY-Q[1-4]'
    return {"valid": valid, "description": desc}
