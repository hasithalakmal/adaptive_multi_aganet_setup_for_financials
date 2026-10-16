def process(*args):
    code=args[0] if args else ''
    valid=False
    description=''
    if isinstance(code,str) and len(code)==3 and code.isupper() and code.isalpha():
        if code in {'USD','EUR','GBP','JPY','CHF','AUD','CAD','CNY','NZD','SEK'}:
            valid=True
            description='valid ISO 4217 code'
        else:
            description='unrecognized ISO 4217 code'
    else:
        description='invalid format'
    return {'valid':valid,'description':description}
