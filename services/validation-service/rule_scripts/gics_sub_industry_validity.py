import re

def process(*args):
    sub = args[0] if args else None
    # small representative sample of GICS sub‑industries
    sample = {
        "Oil & Gas Exploration & Production",
        "Software—Application",
        "Banking",
        "Pharmaceuticals",
        "Internet Services & Infrastructure",
        "Automobile Manufacturers",
        "Renewable Energy",
        "Semiconductors",
        "Real Estate Investment Trusts",
        "Consumer Staples",
    }
    valid = isinstance(sub, str) and sub in sample
    return {"valid": valid, "description": "Valid GICS sub‑industry" if valid else "Invalid or unknown GICS sub‑industry"}
