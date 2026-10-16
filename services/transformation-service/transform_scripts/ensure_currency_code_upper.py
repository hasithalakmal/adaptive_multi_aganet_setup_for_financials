def process(*args):
    currency_original=args[0]
    return {'outputs':{'currency_original':currency_original.upper()}}
