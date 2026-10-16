def process(*args):
    opinc, ebitda = args
    try:
        opinc=float(opinc); ebitda=float(ebitda)
        valid=ebitda<=opinc
        desc='EBITDA <= OPINC' if valid else 'EBITDA exceeds OPINC'
    except Exception:
        valid=False; desc='Invalid numeric input'
    return {'valid':valid,'description':desc}
