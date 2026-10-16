import re

def process(*args):
    exchange, country, currency_original = args
    mapping={'USA':'USD','CANADA':'CAD','MEXICO':'MXN','UK':'GBP','EU':'EUR'}
    expected=mapping.get(country.upper())
    if not expected:
        return{'valid':False,'description':'Unknown country'}
    if currency_original.upper()==expected:
        return{'valid':True,'description':'Currency matches'}
    return{'valid':False,'description':'Currency does not match expected '+expected}}