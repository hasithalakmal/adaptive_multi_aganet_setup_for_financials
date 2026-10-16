def process(*args):
    try:
        eps, dps = float(args[0]), float(args[1])
    except Exception:
        return {'valid': False, 'description': 'non‑numeric input'}
    if eps >= dps:
        return {'valid': True, 'description': 'EPS >= DPS'}
    return {'valid': False, 'description': 'EPS < DPS'}