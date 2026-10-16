seen = set()

def process(*args):
    if len(args) < 2:
        return {"valid": False, "description": "Insufficient arguments"}
    ticker, reportyear = args[0], args[1]
    key = (ticker, reportyear)
    if key in seen:
        return {"valid": False, "description": f"Duplicate ticker '{ticker}' for year {reportyear}"}
    seen.add(key)
    return {"valid": True, "description": "Unique ticker for this report year"}
