import re

def process(*args):
    reporting_period = args[0] if args else ''
    patterns = [r'^\d{4}-\d{2}-\d{2}$', r'^\d{4}-Q[1-4]$']
    valid = any(re.match(p, str(reporting_period)) for p in patterns)
    return {'valid': valid, 'description': 'Standard reporting period format (YYYY-MM-DD or YYYY-QN)'}