def process(*args):
    try:
        basic = float(args[0])
        diluted = float(args[1])
    except (ValueError, TypeError):
        return {'valid': False, 'description': 'Invalid numeric input'}
    if diluted >= basic:
        return {'valid': True, 'description': 'Diluted shares >= Basic shares'}
    else:
        return {'valid': False, 'description': 'Diluted shares < Basic shares'}