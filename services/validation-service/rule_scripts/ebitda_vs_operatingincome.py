def process(*args):
    ebitda, operatingincome = args
    try:
        valid = float(ebitda) >= float(operatingincome)
    except Exception:
        valid = False
    desc = 'EBITDA must be at least as large as operating income.'
    return {'valid': valid, 'description': desc}