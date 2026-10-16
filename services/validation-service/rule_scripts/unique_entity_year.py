def process(ticker, reportyear):
    if ticker is None or reportyear is None:
        return {"valid": False, "description": "Ticker or reportyear is None"}
    try:
        yr = int(reportyear)
        if not (1900 <= yr <= 2100):
            return {"valid": False, "description": "Reportyear out of range 1900-2100"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Reportyear is not a valid integer"}
    if len(str(ticker).strip()) < 1:
        return {"valid": False, "description": "Ticker is empty"}
    return {"valid": True, "description": "Ticker and reportyear combination is valid"}