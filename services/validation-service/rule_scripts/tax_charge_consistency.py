def process(*args):
    pb, pa, tc = args
    try:
        valid = abs((pb - pa) - tc) < 1e-9
        desc = 'Tax charge consistent' if valid else 'Tax charge inconsistent'
    except Exception as e:
        valid = False
        desc = f'Error: {e}'
    return {'valid': valid, 'description': desc}
