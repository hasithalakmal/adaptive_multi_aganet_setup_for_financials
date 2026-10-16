def process(*args):
    try:
        s, l, t = (float(a) if a is not None else 0.0 for a in args[:3])
        valid = (s + l) <= t
        desc = 'Debt sum <= Total Liabilities' if valid else 'Debt sum exceeds Total Liabilities'
    except (ValueError, TypeError):
        valid, desc = False, 'Invalid numeric input'
    return {'valid': valid, 'description': desc}