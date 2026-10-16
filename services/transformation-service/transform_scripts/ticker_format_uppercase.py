def process(*args):
    ticker=args[0]
    return {"outputs": {"ticker": ticker.upper()}}