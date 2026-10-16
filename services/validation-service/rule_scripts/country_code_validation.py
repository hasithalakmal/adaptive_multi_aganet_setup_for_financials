def process(*args):
    country=args[0] if args else ''
    import re
    valid=bool(re.fullmatch(r'[A-Z]{2}', country))
    return {'valid':valid,'description':f'Country code {country} is {'valid' if valid else 'invalid'}'}