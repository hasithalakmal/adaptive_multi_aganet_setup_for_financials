def process(*args):
    try:
        grossp, opinc = args
        g, o = float(grossp), float(opinc)
        if o <= g:
            return {'valid': True, 'description': 'opinc is less than or equal to grossp'}
        return {'valid': False, 'description': 'opinc exceeds grossp'}
    except Exception as e:
        return {'valid': False, 'description': f'validation error: {e}'}