def process(*args):
    if len(args[0]) != 3 or not args[0].isalpha():
        return {'valid': False, 'description': 'Invalid currency code'}
    return {'valid': True, 'description': ''}