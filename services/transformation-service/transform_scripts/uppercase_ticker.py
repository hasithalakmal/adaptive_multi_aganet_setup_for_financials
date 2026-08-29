def process(*args):
    ticker = args[0]
    if ticker is None:
        return {"outputs": {"ticker": None}}
    return {"outputs": {"ticker": str(ticker).upper().strip()}}
