def process(*args):
    try:
        pretax, tax, net = map(float, args)
    except Exception:
        return {'valid': False, 'description': 'Inputs must be numbers'}
    diff = round(pretax - tax, 4)
    if abs(diff - net) <= 0.01:
        return {'valid': True, 'description': 'Values consistent'}
    return {'valid': False, 'description': f'Expected net {diff:.4f} but got {net:.4f}'}