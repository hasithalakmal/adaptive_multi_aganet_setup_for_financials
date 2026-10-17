def process(*args):
    gics_sector=args[0]
    sectors={"Energy","Materials","Industrials","Consumer Discretionary","Consumer Staples","Health Care","Financials","Information Technology","Telecommunications","Utilities","Real Estate"}
    valid=bool(gics_sector) and gics_sector in sectors
    desc="" if valid else "gics_sector not in standard sectors"
    return {"valid":valid,"description":desc}
