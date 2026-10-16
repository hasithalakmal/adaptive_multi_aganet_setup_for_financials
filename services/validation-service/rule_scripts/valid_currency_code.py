import re
def process(*args):
    currency = args[0]
    if currency is None:
        return {"valid": False, "description": "Currency is None"}
    if not isinstance(currency, str):
        return {"valid": False, "description": "Currency is not a string"}
    currency = currency.strip().upper()
    if not re.fullmatch(r'\w{3}', currency):
        return {"valid": False, "description": "Currency must be exactly 3 characters"}
    return {"valid": True, "description": f"Valid currency code: {currency}"}