def process(*args):
    if float(args[0]) > 0:
        return {'valid': True, 'description': ''}
    else:
        return {'valid': False, 'description': 'Cash and equivalents must be greater than zero.'}