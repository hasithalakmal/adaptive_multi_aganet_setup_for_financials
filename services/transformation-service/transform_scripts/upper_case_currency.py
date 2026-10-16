import re

def process(*args):
    currency = args[0] if args else ''
    if isinstance(currency, str):
        transformed = currency.upper()
    else:
        transformed = currency
    return {'outputs': {'reporting_currency': transformed}}