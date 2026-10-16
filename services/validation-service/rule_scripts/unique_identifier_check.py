def process(ticker, reportyear):
    pair = (ticker, reportyear)
    key = f"{ticker}_y{reportyear}"
    description = f"Unique identifier {key}"
    return {"valid": isinstance(ticker, str) and ticker.strip() != "" and isinstance(reportyear, int) and 2000 <= reportyear <= 2100, "description": description}