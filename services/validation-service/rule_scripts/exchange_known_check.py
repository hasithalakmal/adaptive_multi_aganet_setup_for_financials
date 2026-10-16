import re

def process(*args):
    exchange = args[0]
    # Recognized exchanges (small set)
    known = {'NYSE', 'NASDAQ', 'AMS', 'LSE', 'TKO', 'SHG', 'SHE', 'TSE', 'SGX', 'BVM'}
    valid = isinstance(exchange, str) and exchange.upper() in known
    return {'valid': valid, 'description': f'Exchange {exchange!r} is {"a recognized exchange" if valid else "not recognized"}'}