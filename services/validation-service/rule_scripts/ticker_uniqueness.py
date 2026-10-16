def process(*args):
    ticker, year = args
    if not hasattr(process, "_seen"):
        process._seen = set()
    key = (ticker, year)
    if key in process._seen:
        return {"valid": False, "description": f"Duplicate ticker '{ticker}' for year {year}."}
    process._seen.add(key)
    return {"valid": True, "description": f"Ticker '{ticker}' is unique for year {year}."}