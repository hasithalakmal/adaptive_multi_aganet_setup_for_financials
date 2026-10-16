def process(*args):
    netincome, operatingincome = args
    try:
        valid = float(netincome) <= float(operatingincome)
    except Exception:
        valid = False
    description = f"Net income {'is' if valid else 'exceeds'} operating income"
    return {'valid': valid, 'description': description}
