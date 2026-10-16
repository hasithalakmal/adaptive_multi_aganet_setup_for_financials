import re
def process(country_iso):
    valid = isinstance(country_iso, str) and re.fullmatch(r'[A-Z]{2}', country_iso) is not None
    return {"valid": bool(valid), "description": "Valid ISO 3166-1 alpha-2 country code" if valid else "Invalid ISO 3166-1 alpha-2 country code"}