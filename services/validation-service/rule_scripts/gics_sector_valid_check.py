def process(*args):
    sector = args[0] if args else None
    valid_sectors = {
        "Energy","Materials","Industrials","Consumer Discretionary",
        "Consumer Staples","Health Care","Financials","Information Technology",
        "Communication Services","Utilities"
    }
    if isinstance(sector, str) and sector in valid_sectors:
        return {"valid": True, "description": "Sector is valid."}
    return {"valid": False, "description": f"Invalid sector: {sector!r}. Expected one of {sorted(valid_sectors)}."}