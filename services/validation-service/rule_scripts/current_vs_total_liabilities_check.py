def process(*args):
    current, total = args
    try:
        cur_val = float(current)
        tot_val = float(total)
    except Exception:
        return {'valid': False, 'description': 'Inputs must be numeric'}
    if cur_val <= tot_val:
        return {'valid': True, 'description': 'Current liabilities within total'}
    return {'valid': False, 'description': 'Current liabilities exceed total'}