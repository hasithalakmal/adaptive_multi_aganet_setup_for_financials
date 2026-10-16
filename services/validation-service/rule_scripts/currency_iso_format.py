def process(*args):
    cur = args[0] if args else ''
    if not isinstance(cur, str) or len(cur) != 3 or not cur.isalpha() or not cur.isupper():
        return {"valid": False, "description": f'Invalid ISO 4217 code: {cur!r} (must be 3 uppercase letters)'}
    if cur in {'USD', 'EUR', 'GBP', 'JPY', 'CHF', 'AUD', 'CAD', 'CNY', 'INR', 'SEK'}: 
        return {"valid": True, "description": f'Valid ISO 4217 code: {cur}'}
    return {"valid": True, "description": f'Likely valid ISO 4217 code: {cur}'}
