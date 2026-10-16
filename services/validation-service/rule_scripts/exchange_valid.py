import re

def process(*args):
    exchange = args[0] if args else None
    if exchange is None:
        return {'valid': False, 'description': 'Exchange field is missing'}
    exchange = str(exchange).strip().upper()
    if not exchange:
        return {'valid': False, 'description': 'Exchange field is empty'}
    if re.fullmatch(r'[A-Z0-9\-]{1,10}', exchange):
        return {'valid': True, 'description': f'Exchange identifier {exchange} is valid'}
    return {'valid': False, 'description': f'Exchange identifier {exchange} contains invalid characters'}