def process(*args):
    sub, sec = args[:2]
    # minimal mapping of sector to allowed sub‑industry prefixes (heuristic)
    mapping = {
        "Energy": ["Oil & Gas", "Renewable Energy"],
        "Materials": ["Chemicals", "Metals"],
        "Industrials": ["Aerospace", "Construction"],
        "Consumer Discretionary": ["Automobiles", "Retail"],
        "Consumer Staples": ["Food Products", "Household Products"],
        "Health Care": ["Pharmaceuticals", "Health Services"],
        "Financials": ["Banks", "Insurance"],
        "Information Technology": ["Software", "Hardware"],
        "Communication Services": ["Telecom", "Media"],
        "Utilities": ["Electric Utilities", "Water Utilities"],
        "Real Estate": ["REITs", "Real Estate Management"]
    }
    valid = False
    if isinstance(sub, str) and isinstance(sec, str):
        allowed = mapping.get(sec, [])
        # check if sub starts with any allowed prefix (simple heuristic)
        valid = any(sub.startswith(p) for p in allowed)
    return {"valid": valid, "description": "Valid GICS sub‑industry for sector" if valid else "Invalid GICS sub‑industry for sector"}
