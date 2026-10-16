def process(*args):
    cur = args[0]
    valid = isinstance(cur, str) and len(cur) == 3 and cur.isalpha() and cur.isupper()
    return {"valid": valid, "description": f"reporting_currency '{cur}' is {'valid' if valid else 'invalid'} ISO 4217 code"}