def process(*args):
    try:
        dps, eps = args
        dps_val = float(dps)
        eps_val = float(eps)
    except Exception:
        return {'valid': False, 'description': 'Inputs must be numeric'}
    if dps_val <= eps_val:
        return {'valid': True, 'description': 'dps <= eps'}
    return {'valid': False, 'description': 'dps > eps'}