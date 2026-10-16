def process(*args):
    exchange = args[0] if args else None
    known = {'NYSE','NASDAQ','LSE','TSX','ASX','BSE','HKEX','SSE','JPX','EURONEXT'}
    if not isinstance(exchange, str):
        return {"valid": False, "description": "Exchange must be a string"}
    exch = exchange.strip().upper()
    if exch in known:
        return {"valid": True, "description": f"'{exchange}' is a recognized exchange identifier"}
    return {"valid": False, "description": f"'{exchange}' is not a known exchange identifier"}