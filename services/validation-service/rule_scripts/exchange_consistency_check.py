import re

def process(*args):
    ticker, exchange = args
    ticker = str(ticker).strip().upper()
    exchange = str(exchange).strip().upper()
    patterns = {
        'NYSE': r'^[A-Z]{1,4}$',
        'NASDAQ': r'^[A-Z]{1,4}$',
        'AMEX': r'^[A-Z]{1,4}$',
        'LSE': r'^[A-Z]{3,4}$',
        'TSX': r'^[A-Z]{2,4}$',
    }
    pattern = patterns.get(exchange)
    if not pattern:
        return {'valid': False, 'description': f'Unsupported exchange {exchange}'}
    valid = bool(re.fullmatch(pattern, ticker))
    desc = 'Ticker matches exchange pattern' if valid else f'Ticker "{ticker}" invalid for {exchange}'
    return {'valid': valid, 'description': desc}
