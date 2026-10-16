def process(*args):
    if args[0] >= 0:
        return {'valid': True, 'description': ''}
    else:
        return {'valid': False, 'description': 'Negative value'}