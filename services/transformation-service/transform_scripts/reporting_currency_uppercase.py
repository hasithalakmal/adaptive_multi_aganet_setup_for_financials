def process(*args):
    currency = args[0] if args else ''
    return {"outputs": {"reporting_currency": str(currency).upper()}}