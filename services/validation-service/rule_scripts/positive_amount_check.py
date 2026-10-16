def process(*args):
    if any(not 0 <= arg <= 1000000 for arg in args):
        return {'valid': False, 'description': 'Amounts must be non-negative and no more than one million.'}
    else:
        return {'valid': True, 'description': None}