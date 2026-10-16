import re

def process(country_iso):
    valid = isinstance(country_iso, str) and len(country_iso) == 2 and country_iso.isalpha() and country_iso.isupper()
    return {"valid": valid, "description": "country_iso must be a valid 2-letter ISO country code"}