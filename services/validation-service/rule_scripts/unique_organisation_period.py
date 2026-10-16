import re

def process(org, period):
    def clean(s):
        if not isinstance(s, str) or not s.strip():
            return None
        return re.sub(r'\s+', ' ', s.strip().lower())
    o = clean(org)
    p = clean(period)
    if o is None or p is None:
        return {'valid': False, 'description': 'Missing organisation_name or reporting_period'}
    # Heuristic: period should be a year (4 digits) or a range / ISO-like token
    ok_period = bool(re.fullmatch(r'\d{4}(-\d{0,4})?', p))
    if not ok_period:
        return {'valid': False, 'description': 'reporting_period should be a year (YYYY) or range (YYYY-YYYY)'}
    return {'valid': True, 'description': 'Organisation-period pair is well-formed'}