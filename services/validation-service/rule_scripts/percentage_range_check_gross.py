def process(*args):
    try:
        pct = float(args[0])
    except (ValueError, TypeError):
        return {'valid': False, 'description': 'Gross margin percentage is not numeric'}
    if 0 <= pct <= 100:
        return {'valid': True, 'description': 'Gross margin percentage within range'}
    else:
        return {'valid': False, 'description': 'Gross margin percentage out of bounds'}