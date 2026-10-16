def process(*args):
    try:
        opinc, ebitda = args
        opinc = float(opinc)
        ebitda = float(ebitda)
    except Exception:
        return {'valid': False, 'description': 'Invalid numeric inputs'}
    if ebitda <= opinc:
        return {'valid': True, 'description': 'EBITDA does not exceed operating income'}
    return {'valid': False, 'description': 'EBITDA exceeds operating income'}