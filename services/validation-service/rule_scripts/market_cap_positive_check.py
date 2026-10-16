def process(*args):
    market_cap = args[0] if args else None
    valid = isinstance(market_cap,(int,float)) and market_cap>=0
    return {"valid":valid,"description":"Market cap must be non‑negative"}