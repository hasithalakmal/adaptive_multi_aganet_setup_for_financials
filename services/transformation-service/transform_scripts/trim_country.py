def process(*args):
    country=args[0] if args else ''
    trimmed=country.strip() if isinstance(country,str) else ''
    return {'outputs':{'country':trimmed}}