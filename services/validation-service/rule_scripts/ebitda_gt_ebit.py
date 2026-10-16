def process(*args):
    ebitda, ebit = args
    try:
        ebitda_val = float(ebitda)
        ebit_val = float(ebit)
    except Exception:
        return {'valid': False, 'description': 'non numeric values'}
    if ebitda_val >= ebit_val:
        return {'valid': True, 'description': 'EBITDA >= EBIT'}
    else:
        return {'valid': False, 'description': 'EBITDA < EBIT'}