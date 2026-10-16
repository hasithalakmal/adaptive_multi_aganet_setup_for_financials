def process(*args):
    ebitda, ebit = args
    valid = ebitda >= ebit
    desc = 'EBITDA >= EBIT' if valid else 'EBITDA < EBIT'
    return {'valid': valid, 'description': desc}