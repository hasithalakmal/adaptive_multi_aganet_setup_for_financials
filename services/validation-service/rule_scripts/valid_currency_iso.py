import re

def process(*args):
    code=args[0] if args else ''
    if not isinstance(code,str):
        return {'valid':False,'description':'not a string'}
    if not re.fullmatch(r'[A-Z]{3}',code):
        return {'valid':False,'description':'invalid format'}
    common={'USD','EUR','JPY','GBP','AUD','CAD','CHF','CNY','HKD','NZD'}
    if code not in common:
        return {'valid':False,'description':'unrecognized currency'}
    return {'valid':True,'description':'valid'}