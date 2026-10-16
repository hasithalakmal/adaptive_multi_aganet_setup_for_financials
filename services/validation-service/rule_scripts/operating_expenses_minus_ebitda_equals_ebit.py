def process(*args):
    try:
        oe, ebitda, ebit = map(float, args)
        valid = abs((oe - ebitda) - ebit) < 1e-6
        desc = 'Valid' if valid else 'Mismatch'
        return {'valid': valid, 'description': desc}
    except Exception as e:
        return {'valid': False, 'description': str(e)}