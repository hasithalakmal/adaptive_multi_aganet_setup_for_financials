def process(*args):
    shareholders_equity, retained_earnings, minority_interest = args
    try:
        total = float(retained_earnings) + float(minority_interest)
        eq = float(shareholders_equity)
        valid = abs(eq - total) < 1e-6
        desc = 'Shareholders equity matches sum of retained earnings and minority interest.' if valid else 'Shareholders equity does not match sum of retained earnings and minority interest.'
    except Exception:
        valid = False
        desc = 'Invalid input types for numeric comparison.'
    return {'valid': valid, 'description': desc}
