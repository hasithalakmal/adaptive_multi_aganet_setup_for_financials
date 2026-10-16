import re
def process(country_iso):
    if country_iso is None:
        return {"valid": False, "description": "country_iso is None"}
    if not isinstance(country_iso, str) or not (3 <= len(country_iso) <= 3):
        return {"valid": False, "description": "country_iso must be a 3-letter string"}
    if not re.fullmatch(r"[A-Z]{3}", country_iso):
        return {"valid": False, "description": "country_iso must be uppercase alpha-3"}
    known = {"USA", "GBR", "FRA", "DEU", "JPN", "CHN", "IND", "BRA", "CAN", "AUS"}
    valid = country_iso in known
    status = "Valid" if valid else "Potentially valid but not in common set"
    return {"valid": valid, "description": status}