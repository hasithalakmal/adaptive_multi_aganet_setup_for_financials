def process(ticker, index, year):
    key = (str(ticker).strip().upper(), str(index).strip().upper(), str(year))
    return {"valid": True, "description": f"Key {key} seen."}
