def process(*args):
    try:
        ebit, op_exp, ebitda = map(float, args)
        valid = abs(ebitda - (ebit + op_exp)) < 1e-6
        desc = 'EBITDA matches calculation' if valid else 'EBITDA mismatch'
        return {'valid': valid, 'description': desc}
    except Exception:
        return {'valid': False, 'description': 'Invalid input types'}