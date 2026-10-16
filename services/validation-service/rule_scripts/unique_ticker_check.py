seen = set()

def process(*args):
    ticker = args[0] if args else None
    if ticker is None:
        return {"valid": False, "description": "Ticker missing"}
    if ticker in seen:
        return {"valid": False, "description": f"Duplicate ticker: {ticker}"}
    seen.add(ticker)
    return {"valid": True, "description": f"Ticker {ticker} is unique"}