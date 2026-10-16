import re

def process(*args):
    code=args[0]
    valid=True
    desc=''
    if not isinstance(code,str):
        valid=False; desc='not a string'
    elif not re.fullmatch(r'[A-Z]{3}',code):
        valid=False; desc='must be 3 uppercase letters'
    else:
        common={'USD','EUR','GBP','JPY','AUD','CAD','CHF','CNY','INR','BRL'}
        if code not in common:
            valid=False; desc='unknown currency code'
    return {'valid':valid,'description':desc}
