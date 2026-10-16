def process(sector):
    allowed = ["automotive", "aerospace", "electronics", "pharmaceutical", "textile", "steel", "chemical", "food", "banking", "insurance"]
    desc = "" if sector in allowed else "Sector not in allowed list"
    return {"valid": sector in allowed, "description": desc if desc else "OK"}