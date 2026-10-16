def process(*args):
    sector, sub = args[:2]
    # simple heuristic: define a tiny mapping of sectors to allowed sub‑industries
    mapping = {
        "Energy": {"Oil & Gas Exploration", "Oil & Gas Equipment"},
        "Materials": {"Chemicals", "Metals & Mining"},
        "Industrials": {"Aerospace & Defense", "Transportation"},
        "Consumer Discretionary": {"Automobiles", "Retail"},
        "Consumer Staples": {"Food & Staples Retailing", "Beverages"},
        "Health Care": {"Pharmaceuticals", "Health Care Equipment"},
        "Financials": {"Banks", "Insurance"},
        "Information Technology": {"Software", "Semiconductors"},
        "Communication Services": {"Media", "Telecom Services"},
        "Utilities": {"Electric Utilities", "Water Utilities"},
        "Real Estate": {"REITs", "Real Estate Management"},
    }
    valid = sub in mapping.get(sector, set())
    desc = "Valid" if valid else f"Sub‑industry '{sub}' does not match sector '{sector}'."
    return {"valid": valid, "description": desc}
