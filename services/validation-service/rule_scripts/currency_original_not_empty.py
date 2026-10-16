def process(*args):
    currency_original=args[0] if args else ''
    if isinstance(currency_original,str) and currency_original.strip():
        return {'valid':True,'description':''}
    return {'valid':False,'description':'currency_original must be non-empty string'}