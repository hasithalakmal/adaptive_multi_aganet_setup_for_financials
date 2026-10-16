def process(*args):
    company=args[0] if args else ''
    trimmed=str(company).strip()
    return {'outputs':{'company':trimmed}}