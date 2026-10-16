import re

def process(*args):
    ticker=args[0]
    valid=bool(re.fullmatch(r"^[A-Z0-9]{1,5}$", str(ticker)))
    return {"valid":valid, "description":"" if valid else "Ticker must be 1-5 uppercase alphanumeric characters"}