import re

def process(country_iso):
    if not isinstance(country_iso, str):
        return {"valid": False, "description": "Not a string"}
    s = country_iso.strip()
    if not re.fullmatch(r"[A-Z]{3}", s):
        return {"valid": False, "description": "Not 3 uppercase alpha chars"}
    common = {"USA","GBR","DEU","FRA","JPN","CAN","AUS","ITA","ESP","MEX"}
    return {"valid": s in common or s.isalpha(), "description": f"ISO3 format: {s}"}