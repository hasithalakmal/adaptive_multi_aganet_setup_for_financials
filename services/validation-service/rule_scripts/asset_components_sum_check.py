def process(*args):
    try:
        tnca, tca, ta = args
        valid = (tnca + tca) == ta
        desc = 'Valid' if valid else f'Invalid: {tnca}+{tca}!={ta}'
        return {'valid': valid, 'description': desc}
    except Exception as e:
        return {'valid': False, 'description': f'Error: {e}'}