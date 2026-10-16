def process(*args):
    s=args[0] if args else ''
    valid=bool(s and s.strip())
    return {'valid':valid,'description':'Non-empty string' if valid else 'Empty or whitespace only'}