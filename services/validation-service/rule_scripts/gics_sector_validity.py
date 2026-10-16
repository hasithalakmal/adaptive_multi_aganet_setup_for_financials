SECTORS = {
    "Energy", "Materials", "Industrials", "Consumer Discretionary",
    "Consumer Staples", "Health Care", "Financials", "Information Technology",
    "Communication Services", "Utilities", "Real Estate"
}

def process(*args):
    sector = str(args[0]).strip() if args else ""
    return {"valid": sector in SECTORS, "description": f"GICS sector must be one of the 11 official sectors"}