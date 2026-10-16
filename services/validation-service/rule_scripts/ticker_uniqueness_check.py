seen = set()

def process(*args):
    ticker, year = args
    key = (ticker, year)
    if key in seen:
        return {"valid": False, "description": f"Duplicate ticker {ticker} for year {year}"}
    seen.add(key)
    return {"valid": True, "description": "Unique ticker-year pair"}
