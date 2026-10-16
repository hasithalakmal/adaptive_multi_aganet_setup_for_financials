def process(*args):
    sub, sector = args
    # small sample mapping of sector to allowed sub‑industries
    mapping = {
        "Energy": {"Oil & Gas Exploration", "Renewable Energy"},
        "Materials": {"Chemicals", "Construction Materials"},
        "Industrials": {"Aerospace", "Transportation"},
        "Consumer Discretionary": {"Automobiles", "Retail"},
        "Consumer Staples": {"Food Products", "Beverages"},
        "Health Care": {"Pharmaceuticals", "Medical Devices"},
        "Financials": {"Banking", "Insurance"},
        "Information Technology": {"Software", "Semiconductors"},
        "Communication Services": {"Telecom Services", "Media"},
        "Utilities": {"Electric Utilities", "Water Utilities"},
        "Real Estate": {"REITs", "Property Management"},
    }
    allowed = mapping.get(sector, set())
    valid = sub in allowed
    return {"valid": valid, "description": f"Sub‑industry {'is' if valid else 'is not'} valid for sector {sector}"}
