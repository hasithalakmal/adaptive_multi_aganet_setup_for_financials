def process(*args):
    cash, current = args
    if cash is None or current is None:
        return {'valid': False, 'description': 'Missing input values'}
    try:
        cash_val = float(cash)
        current_val = float(current)
    except Exception:
        return {'valid': False, 'description': 'Inputs must be numeric'}
    if cash_val <= current_val:
        return {'valid': True, 'description': ''}
    return {'valid': False, 'description': 'cash_and_equivalents exceed current_assets'}