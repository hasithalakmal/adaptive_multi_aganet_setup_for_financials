def process(*args):
    exchange = args[0] if args else None
    if exchange is None:
        return {"valid": False, "description": "Missing exchange"}
    valid_exchanges = {"NYSE", "NASDAQ", "LSE", "TSE", "HLSE", "AMEX", "TSX", "BSE", "NSE", "ASX"}
    val = str(exchange).strip().upper()
    if val in valid_exchanges:
        return {"valid": True, "description": f"Known exchange: {val}"}
    return {"valid": False, "description": f"Unknown exchange: {exchange}"}