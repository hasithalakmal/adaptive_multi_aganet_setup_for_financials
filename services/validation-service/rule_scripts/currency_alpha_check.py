import re
def process(*args):
    currency = args[0] if args else ''
    if isinstance(currency, str) and len(currency) == 3 and currency.isalpha() and currency.isupper():
        valid = bool(re.match(r'^[A-Z]{3}$', currency))
        description = 'Valid 3-letter alpha currency code' if valid else 'Invalid 3-letter alpha currency code'
    else:
        valid = False
        description = 'Invalid currency code format'
    return {"valid": valid, "description": description}