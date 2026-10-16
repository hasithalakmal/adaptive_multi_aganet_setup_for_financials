def process(*args):
    nm=args[0]
    try:
        val=float(nm)
        valid=0.0<=val<=100.0
    except Exception:
        valid=False
    return {'valid':valid,'description':'Net margin percentage within 0-100'}