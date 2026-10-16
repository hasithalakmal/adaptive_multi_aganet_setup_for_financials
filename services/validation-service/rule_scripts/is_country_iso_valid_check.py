def process(*args):
    country_iso = args[0]
    if len(country_iso) != 2 and len(country_iso) != 3:
        return {'valid': False, 'description': 'Invalid ISO code length.'}
    import re
    pattern = r'^[A-Z]{1,2}$
    if not re.match(pattern, country_iso[:2]):
        return {'valid': False, 'description': 'Invalid country code format.'}
    return {'valid': True, 'description': None}