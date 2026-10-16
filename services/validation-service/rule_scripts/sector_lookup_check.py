def process(*args):
    sector, sub_sector = args
    tax = {
        "Technology": {"Software", "Hardware"},
        "Finance": {"Banking", "Insurance"},
        "Healthcare": {"Pharma", "Medical Devices"},
    }
    if not isinstance(sector, str) or not isinstance(sub_sector, str):
        return {"valid": False, "description": "Sector and sub_sector must be strings"}
    if sector not in tax:
        return {"valid": False, "description": f"Sector '{sector}' not in approved list"}
    if sub_sector not in tax[sector]:
        return {"valid": False, "description": f"Sub-sector '{sub_sector}' not valid for sector '{sector}'"}
    return {"valid": True, "description": "Sector and sub-sector are valid"}