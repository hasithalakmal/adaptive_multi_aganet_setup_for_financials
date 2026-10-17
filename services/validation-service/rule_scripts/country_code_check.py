def process(*args):
    import re
    country=args[0] if args else ''
    valid=bool(re.fullmatch(r'[A-Z]{2}', country))
    desc='valid country code' if valid else 'invalid country code'
    return {'valid':valid,'description':desc}