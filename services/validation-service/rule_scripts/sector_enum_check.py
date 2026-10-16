def process(*args):
    sector, sub_sector = args
    allowed = {
        "Technology": {"Software", "Hardware"},
        "Healthcare": {"Pharma", "Medical Devices"},
        "Finance": {"Banking", "Insurance"},
        "Energy": {"Oil", "Renewables"},
    }
    if sector not in allowed:
        return {"valid": False, "description": f"Sector '{sector}' not recognized"}
    if sub_sector not in allowed[sector]:
        return {"valid": False, "description": f"Sub-sector '{sub_sector}' not valid for sector '{sector}'"}
    return {"valid": True, "description": "Sector and sub-sector are valid"}