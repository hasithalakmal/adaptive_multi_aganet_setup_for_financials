def process(*args):
    total_liabilities = args[0]
    if total_liabilities < 0:
        return {'valid': False, 'description': 'Total liabilities must be non-negative.'}
    else:
        return {'valid': True, 'description': ''}