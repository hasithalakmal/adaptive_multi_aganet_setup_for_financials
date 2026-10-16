def process(*args):
    if abs(args[0] - args[1]) < 1e-6:
        return {'valid': True, 'description': ''}
    else:
        return {'valid': False, 'description': 'Zero sum check failed'}