import re

def process(*args):
    country_iso = args[0]
    if not isinstance(country_iso, str):
        return {"valid": False, "description": "country_iso must be a string"}
    valid = len(country_iso) == 2 and country_iso.isalpha() and country_iso.isupper()
    return {"valid": valid, "description": f"country_iso={'valid' if valid else 'invalid'} 2-character ISO 3166-1 code"}