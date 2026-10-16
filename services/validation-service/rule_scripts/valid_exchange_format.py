def process(exchange):
    if not isinstance(exchange, str):
        return {"valid": False, "description": "Exchange must be a string"}
    ex = exchange.strip().upper()
    if not ex or len(ex) > 8 or any(c not in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' for c in ex):
        return {"valid": False, "description": "Exchange must contain only uppercase letters (max 8 chars)"}
    common = {"NYSE", "NASDAQ", "LSE", "AMS", "TSE", "OSE", "EPA", "BVL"}
    if ex not in common and not (3 <= len(ex) <= 5):
        return {"valid": False, "description": "Unrecognized exchange code"}
    return {"valid": True, "description": f"Valid exchange code: {ex}"}
