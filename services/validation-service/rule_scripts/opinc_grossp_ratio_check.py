def process(*args):
    grossp, opinc = args
    valid = opinc <= grossp
    if valid:
        desc = 'Operating income does not exceed gross profit.'
    else:
        desc = 'Operating income exceeds gross profit.'
    return {'valid': valid, 'description': desc}
