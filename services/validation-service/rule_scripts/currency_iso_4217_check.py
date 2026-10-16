def process(*args):
    code=args[0]
    common={'USD','EUR','GBP','JPY','CHF','CAD','AUD','NZD','CNY','HKD'}
    valid=True
    desc=''
    if isinstance(code,str) and len(code)==3 and code.isupper():
        if code not in common:
            valid=False
            desc=f"{code} not in common ISO 4217 list"
    else:
        valid=False
        desc='Invalid format: must be 3 uppercase letters'
    return {'valid':valid,'description':desc}
