def process(gics_sector):
    valid_sectors = {
        "Technology",
        "Healthcare",
        "Financials",
        "Consumer Discretionary",
        "Consumer Staples",
        "Industrials",
        "Energy",
        "Materials",
        "Utilities",
        "Communication Services",
        "Real Estate",
    }
    is_valid = isinstance(gics_sector, str) and gics_sector.strip() in valid_sectors
    return {"valid": is_valid, "description": f"GICS Sector '{gics_sector}' is {'a valid' if is_valid else 'not a valid'} sector name"}