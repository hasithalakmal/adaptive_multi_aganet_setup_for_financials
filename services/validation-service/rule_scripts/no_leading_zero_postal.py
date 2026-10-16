def process(ticker):
    if not isinstance(ticker, str):
        return {"valid": False, "description": "Ticker must be a string"}
    if not ticker.startswith('0') and ticker:
        return {"valid": True, "description": "Ticker does not start with leading zero"}
    return {"valid": False, "description": "Ticker starts with leading zero or is empty"}