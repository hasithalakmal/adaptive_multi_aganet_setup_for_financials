def process(*args):
    reporting_period = args[0]
    try:
        year_str = reporting_period.split('-')[0]
        year = int(year_str)
    except Exception:
        return {'valid': False, 'description': 'Invalid date format'}
    if 2000 <= year <= 2026:
        return {'valid': True, 'description': ''}
    return {'valid': False, 'description': f'Year {year} out of range 2000-2026'}