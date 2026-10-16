def process(*args):
    currency = args[0]
    valid = False
    desc = "Invalid currency code."
    if isinstance(currency, str):
        currency = currency.strip().upper()
        if len(currency) == 3 and currency.isalpha():
            valid = True
            desc = f"Valid ISO 4217 currency code: {currency}"
        else:
            desc = f"Invalid ISO 4217 currency code: {currency}. Must be 3 letters."
    else:
        desc = f"Currency code must be a string, got {type(currency).__name__}."
    return {"valid": valid, "description": desc}