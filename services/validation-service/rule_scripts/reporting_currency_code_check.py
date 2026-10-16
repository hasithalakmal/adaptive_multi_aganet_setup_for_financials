def process(*args):
    try:
        currency=args[0]
        valid=bool(currency) and isinstance(currency,str) and len(currency)==3 and currency.isalpha() and currency.isupper()
        desc='valid ISO currency code' if valid else 'invalid currency code'
    except Exception as e:
        valid=False
        desc='error: '+str(e)
    return {'valid':valid,'description':desc}
