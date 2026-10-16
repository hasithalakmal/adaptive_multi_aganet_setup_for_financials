import re

def process(*args):
    ticker=args[0] if args else ''
    valid=bool(re.fullmatch(r'[A-Z0-9]{1,5}',ticker))
    desc='Ticker format valid' if valid else 'Ticker must be 1-5 uppercase letters or digits'
    return {'valid':valid,'description':desc}