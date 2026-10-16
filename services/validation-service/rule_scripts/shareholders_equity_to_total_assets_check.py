def process(*args):
    ratio = args[0] / args[1]
    if 0 <= ratio <= 10:
        return {'valid': True, 'description': ''}
    else:
        return {'valid': False, 'description': 'Invalid equity to asset ratio'}