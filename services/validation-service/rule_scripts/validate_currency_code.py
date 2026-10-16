import re
def process(currency):
    valid = False
    desc = "Invalid currency code"
    if isinstance(currency, str) and len(currency) == 3 and currency.isalpha() and currency.isupper():
        valid = True
        desc = f"Valid currency code: {currency}"
    return {"valid": valid, "description": desc}