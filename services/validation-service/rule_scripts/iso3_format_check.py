import re

def process(country_iso):
    if not isinstance(country_iso, str):
        return {"valid": False, "description": "country_iso must be a string"}
    if len(country_iso) != 3:
        return {"valid": False, "description": f"country_iso must be 3 characters, got {len(country_iso)}"}
    if not re.match(r'^[A-Z]{3}$', country_iso):
        return {"valid": False, "description": "country_iso must be 3 uppercase letters"}
    return {"valid": True, "description": f"{country_iso} is a valid ISO 3-letter code"}