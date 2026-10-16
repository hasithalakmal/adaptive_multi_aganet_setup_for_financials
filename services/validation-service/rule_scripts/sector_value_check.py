def process(*args):
    sector, sub_sector = args[:2]
    approved = {
        "Technology": {"Software", "Hardware"},
        "Healthcare": {"Pharma", "Devices"},
        "Finance": {"Banking", "Insurance"},
    }
    valid = sector in approved and sub_sector in approved.get(sector, set())
    desc = "Valid" if valid else f"Invalid sector/sub_sector: {sector}/{sub_sector}"
    return {"valid": valid, "description": desc}