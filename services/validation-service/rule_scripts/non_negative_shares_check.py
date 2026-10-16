def process(*args):
    try:
        sb, sd = args
    except Exception:
        return {'valid': False, 'description': 'Invalid input'}
    if sb is None or sd is None:
        return {'valid': False, 'description': 'Missing value'}
    try:
        sb = float(sb)
        sd = float(sd)
    except Exception:
        return {'valid': False, 'description': 'Non-numeric'}
    if sb < 0 or sd < 0:
        return {'valid': False, 'description': 'Shares must be non-negative'}
    return {'valid': True, 'description': 'OK'}