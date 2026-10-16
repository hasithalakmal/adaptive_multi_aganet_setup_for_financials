import re

def process(*args):
    reporting_period=args[0] if args else ''
    valid=bool(re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", reporting_period))
    return {'valid':valid,'description':"ISO8601 YYYY-MM" if valid else "invalid format"}
