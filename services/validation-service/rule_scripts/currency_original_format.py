def process(*args):
    import re
    currency=args[0]
    if isinstance(currency,str) and re.fullmatch(r'[A-Za-z]{3}',currency):
        return {'valid':True,'description':''}
    return {'valid':False,'description':'currency_original must be 3-letter code'}