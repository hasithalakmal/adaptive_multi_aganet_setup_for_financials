def process(gics_sector):
    valid = {
        "Information Technology",
        "Communication Services",
        "Consumer Discretionary",
        "Financials",
        "Health Care",
        "Industrials",
        "Consumer Staples",
        "Utilities",
        "Energy",
        "Real Estate",
        "Materials"
    }
    s = str(gics_sector).strip()
    match = s.lower() in {x.lower() for x in valid}
    return {"valid": match, "description": s if match else f"\"{s}\" is not a valid GICS sector name"}
