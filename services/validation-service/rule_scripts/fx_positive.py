def process(*args):
    try:
        fx_rate=args[0]
        valid=fx_rate>0
    except Exception:
        return {'valid':False,'description':'Invalid input'}
    desc='Positive' if valid else 'Non-positive'
    return {'valid':valid,'description':desc}
