def process(*args):
    try:
        t, i, ta, c = map(float, args)
    except Exception:
        return {'valid': False, 'description': 'Invalid input types'}
    expected = i + ta + c
    if abs(t - expected) < 1e-6:
        return {'valid': True, 'description': 'Valid'}
    return {'valid': False, 'description': f'Mismatch: total_assets {t} != sum {expected}'}