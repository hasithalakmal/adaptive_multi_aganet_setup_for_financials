def process(*args):
    cash_and_equivalents = args[0]
    if (1 <= float(cash_and_equivalents) <= 10000000):
        return {'valid': True, 'description': ''}
    else:
        return {'valid': False, 'description': 'out of range'}