def process(*args):
    currency=args[0] if args else ''
    ok=bool(currency) and len(currency)==3 and currency.isalpha() and currency.isupper()
    return {"valid":ok, "description":"ISO 4217 3-letter code"}