import re

def process(*args):
    period = args[0] if args else None
    pattern = r'^(\d{4}-(0[1-9]|1[0-2])|\d{4}-Q[1-4])$'
    valid = isinstance(period, str) and re.fullmatch(pattern, period) is not None
    desc = ''
    if not valid:
        desc = 'reporting_period must be YYYY-MM or YYYY-Q[1-4]'
    return {'valid': valid, 'description': desc}
