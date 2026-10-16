import re
def process(*args):
    exchange = args[0]
    if not exchange or not isinstance(exchange, str):
        return {"valid": False, "description": "Exchange must be a non-empty string"}
    exchange = exchange.strip()
    if not exchange:
        return {"valid": False, "description": "Exchange must be a non-empty string"}
    if not re.fullmatch(r"[A-Za-z]{1,10}", exchange):
        return {"valid": False, "description": "Exchange must contain only alphabetic characters (1-10 chars)"}
    return {"valid": True, "description": "Valid exchange code"}