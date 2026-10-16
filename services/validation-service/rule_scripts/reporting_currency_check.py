def process(*args):
    reporting_currency=args[0]
    if not isinstance(reporting_currency,str):
        return{'valid':False,'description':'not a string'}
    rc=reporting_currency.strip()
    if len(rc)!=3 or not rc.isalpha() or not rc.isupper():
        return{'valid':False,'description':'invalid format'}
    # small set of common codes for quick validation
    common={'USD','EUR','JPY','GBP','AUD','CAD','CHF','CNY','HKD','NZD'}
    if rc not in common:
        return{'valid':False,'description':'unknown currency'}
    return{'valid':True,'description':'valid'}