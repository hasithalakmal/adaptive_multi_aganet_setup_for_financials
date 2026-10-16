def process(*args):
    sector, sub = args
    # simple taxonomy (example subset)
    taxonomy = {
        "Energy": {"Oil", "Gas", "Renewables"},
        "Technology": {"Software", "Hardware", "AI"},
        "Finance": {"Banking", "Insurance", "Investment"},
        "Healthcare": {"Pharma", "Medical Devices", "Services"},
        "Agriculture": {"Crop Production", "Livestock", "AgriTech"},
    }
    if sector not in taxonomy:
        return {"valid": False, "description": f"Unknown sector '{sector}'."}
    if sub in taxonomy[sector]:
        return {"valid": True, "description": "Sub-sector matches sector."}
    return {"valid": False, "description": f"Sub-sector '{sub}' does not belong to sector '{sector}'."}