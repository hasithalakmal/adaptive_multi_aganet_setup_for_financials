def process(*args):
    gics_sector=args[0] if args else None
    valid_sectors={
        "Energy","Materials","Industrials","Consumer Discretionary","Consumer Staples",
        "Health Care","Financials","Information Technology","Communication Services","Utilities","Real Estate"
    }
    if isinstance(gics_sector,str) and gics_sector.strip() in valid_sectors:
        return {"valid":True,"description":"gics_sector is valid"}
    return {"valid":False,"description":"gics_sector must be one of the official GICS sectors"}