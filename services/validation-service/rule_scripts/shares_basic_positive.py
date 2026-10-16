def process(*args):
    shares_basic_m = args[0]
    try:
        val = float(shares_basic_m)
    except Exception:
        return {'valid': False, 'description': 'shares_basic_m not a number'}
    if val > 0:
        return {'valid': True, 'description': 'Valid'}
    else:
        return {'valid': False, 'description': 'shares_basic_m not greater than zero'}