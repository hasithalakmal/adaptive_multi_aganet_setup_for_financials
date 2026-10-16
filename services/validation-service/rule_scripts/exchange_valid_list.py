def process(*args):
    exchange = args[0] if args else ''
    if not isinstance(exchange, str):
        return {"valid": False, "description": "Exchange must be a string"}
    known = {'NASDAQ', 'NYSE', 'LSE', 'TSX', 'TSE', 'ASX', 'BVMF', 'SIX', 'EAO', 'OSLO'}
    ep = exchange.strip().upper()
    if ep in known:
        return {"valid": True, "description": "Exchange is a known identifier"}
    if len(ep) >= 3 and len(ep) <= 5 and ep.isalpha():
        return {"valid": True, "description": "Exchange format is plausible"}
    return {"valid": False, "description": "Exchange is not a known identifier"}