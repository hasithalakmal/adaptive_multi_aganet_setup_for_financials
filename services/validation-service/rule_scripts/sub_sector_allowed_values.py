def process(*args):
    sub_sector, sector = args[:2]
    allowed = {
        "Technology": {"Software", "Hardware", "AI"},
        "Finance": {"Banking", "Insurance", "Investment"},
        "Healthcare": {"Pharma", "Medical Devices", "Services"},
    }
    valid = sector in allowed and sub_sector in allowed[sector]
    desc = "Valid sub_sector for sector" if valid else f"Invalid sub_sector '{sub_sector}' for sector '{sector}'"
    return {"valid": valid, "description": desc}