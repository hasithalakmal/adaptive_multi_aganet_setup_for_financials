def process(*args):
    try:
        val=float(args[0])
        valid=0<=val<=100
    except Exception:
        valid=False
    description='Net margin percentage must be between 0 and 100 inclusive.'
    return {'valid':valid,'description':description}