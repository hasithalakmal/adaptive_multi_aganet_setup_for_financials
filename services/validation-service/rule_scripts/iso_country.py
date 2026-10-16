import re

def process(country_iso):
    if not isinstance(country_iso, str) or not re.fullmatch(r'[A-Z]{2}', country_iso):
        return {"valid": False, "description": f"Invalid ISO 3166-1 alpha-2 code: {country_iso!r}"}
    return {"valid": True, "description": "Valid ISO 3166-1 alpha-2 code"}