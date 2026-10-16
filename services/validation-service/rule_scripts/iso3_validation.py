import re
def process(country_iso):
    valid = isinstance(country_iso, str) and len(country_iso) == 3 and country_iso.isalpha() and country_iso.isupper()
    return {"valid": valid, "description": "Valid ISO 3166-1 alpha-3 code" if valid else "Invalid ISO 3166-1 alpha-3 code"}