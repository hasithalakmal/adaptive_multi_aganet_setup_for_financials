def process(*args):
    currency=args[0]
    # Simple heuristic: 3 uppercase letters and in a small set of common currencies
    common={'USD','EUR','GBP','JPY','CHF','AUD','CAD','CNY','INR','BRL'}
    if isinstance(currency,str) and len(currency)==3 and currency.isupper():
        if currency in common:
            return {'valid':True,'description':'Valid ISO 4217 code'}
        else:
            return {'valid':False,'description':'Currency code not recognized'}
    else:
        return {'valid':False,'description':'Invalid format, expected 3 uppercase letters'}