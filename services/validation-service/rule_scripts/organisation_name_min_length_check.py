def process(*args):
    name=args[0] if args else ''
    valid=bool(name)
    desc='Organisation name is valid' if valid else 'Organisation name must be at least one character long'
    return {'valid':valid,'description':desc}