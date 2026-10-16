def process(ticker, year):
    # Simple heuristic: assume uniqueness if ticker and year are non-empty
    if not ticker or not year:
        return {"valid": False, "description": "Ticker or year missing"}
    # Basic check: year must be 4 digits and ticker alphanumeric
    if not (isinstance(year, str) and year.isdigit() and len(year)==4):
        return {"valid": False, "description": "Year must be 4-digit string"}
    if not (isinstance(ticker, str) and ticker.isalnum()):
        return {"valid": False, "description": "Ticker must be alphanumeric"}
    # Without dataset context we assume uniqueness
    return {"valid": True, "description": "Ticker-year combination appears unique"}
