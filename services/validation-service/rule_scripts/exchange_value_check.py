import re

def process(*args):
    exchange=args[0] if args else ''
    valid_exchanges={'NYSE','NASDAQ','AMEX','LSE'}
    is_valid=bool(re.match(r'^[A-Za-z]+$',exchange)) and exchange in valid_exchanges
    return {'valid':is_valid,'description':f"{'Valid' if is_valid else 'Invalid'} exchange"}