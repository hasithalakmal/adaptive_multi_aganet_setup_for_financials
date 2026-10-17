def process(*args):
    currency=args[0] if args else ''
    valid=True
    desc=''
    if not isinstance(currency,str):
        valid=False
        desc='Currency must be string'
    else:
        if len(currency)!=3 or not currency.isupper() or not currency.isalpha():
            valid=False
            desc='Currency must be 3 uppercase letters'
        else:
            common={'USD','EUR','GBP','JPY','AUD','CAD','CHF','CNY','SEK','NZD'}
            if currency not in common:
                valid=False
                desc='Currency not recognized'
    return {'valid':valid,'description':desc}}
