import re

def process(*args):
    ticker=args[0]
    valid=re.match(r'^[A-Z0-9]{1,5}$',ticker) is not None
    return {'valid':valid,'description':f"Ticker {'valid' if valid else 'invalid'}: {ticker}"}