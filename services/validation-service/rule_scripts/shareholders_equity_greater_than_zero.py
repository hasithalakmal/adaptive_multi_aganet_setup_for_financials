def process(*args):
    if args[0] > 0:
        return {'valid': True, 'description': ''}
    else:
        return {'valid': False, 'description': 'Shareholders equity is not greater than zero'}