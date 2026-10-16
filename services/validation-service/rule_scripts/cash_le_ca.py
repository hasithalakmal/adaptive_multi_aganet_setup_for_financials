def process(*args):
    cash, ca = args[0], args[1]
    if cash is None or ca is None:
        return {"valid": False, "description": "Value is NULL."}
    valid = cash <= ca
    return {"valid": valid, "description": "Cash must be <= Current Assets."}