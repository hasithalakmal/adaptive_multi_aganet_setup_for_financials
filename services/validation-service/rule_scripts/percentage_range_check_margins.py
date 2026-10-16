def process(*args):
    try:
        g, n = args
        g = float(g)
        n = float(n)
    except Exception:
        return {'valid': False, 'description': 'Invalid numeric values'}
    if 0 <= g <= 100 and 0 <= n <= 100:
        return {'valid': True, 'description': 'Both percentages within range'}
    else:
        return {'valid': False, 'description': 'Percentages out of range'}