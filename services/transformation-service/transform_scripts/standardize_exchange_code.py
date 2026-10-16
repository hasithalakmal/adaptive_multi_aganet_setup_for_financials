def process(*args):
    exchange=args[0] if args else ''
    return {'outputs':{'exchange':exchange.strip().upper()}}