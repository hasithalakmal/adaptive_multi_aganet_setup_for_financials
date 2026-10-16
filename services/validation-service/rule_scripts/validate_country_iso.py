import re

def process(country_iso):
    if not isinstance(country_iso, str):
        return {"valid": False, "description": "Input must be a string"}
    c = country_iso.strip()
    if len(c) == 2 and c.isalpha() and c.upper() == c:
        return {"valid": True, "description": f"Valid ISO 3166-1 alpha-2 code: {c.upper()}"}
    if len(c) == 3 and c.isalpha() and c.upper() == c:
        return {"valid": True, "description": f"Valid ISO 3166-1 alpha-3 code: {c.upper()}"}
    return {"valid": False, "description": f"'{country_iso}' does not match ISO 3166-1 alpha-2 or alpha-3 format"}