def process(*args):
    sectors={"Energy","Materials","Industrials","Consumer Discretionary","Consumer Staples","Health Care","Financials","Information Technology","Communication Services","Utilities"}
    gics_sector=args[0] if args else None
    valid=False
    if isinstance(gics_sector,str):
        valid=gics_sector.strip() in sectors
    return {"valid":valid,"description":"gics_sector must be one of the standard GICS sectors"}