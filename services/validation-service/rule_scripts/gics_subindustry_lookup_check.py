def process(*args):
    sub, sec = args[:2]
    # small heuristic mapping of sector to allowed sub‑industry keywords
    sector_map = {
        "Energy": ["Oil", "Gas", "Coal"],
        "Materials": ["Chemicals", "Metals", "Construction"],
        "Industrials": ["Aerospace", "Machinery", "Transportation"],
        "Consumer Discretionary": ["Retail", "Automobile", "Media"],
        "Consumer Staples": ["Food", "Beverage", "Household"],
        "Health Care": ["Pharma", "Biotech", "Medical"],
        "Financials": ["Bank", "Insurance", "Investment"],
        "Information Technology": ["Software", "Hardware", "Semiconductor"],
        "Communication Services": ["Telecom", "Media", "Internet"],
        "Utilities": ["Electric", "Water", "Gas"],
    }
    valid = False
    if isinstance(sub, str) and isinstance(sec, str):
        keywords = sector_map.get(sec, [])
        # sub‑industry is valid if it contains any keyword of its sector (case‑insensitive)
        valid = any(k.lower() in sub.lower() for k in keywords)
    return {"valid": valid, "description": "sub‑industry matches sector" if valid else "sub‑industry does not match sector"}