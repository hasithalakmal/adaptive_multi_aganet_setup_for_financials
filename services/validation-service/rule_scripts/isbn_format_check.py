def process(country_iso):
    if isinstance(country_iso, str) and len(country_iso) == 2 and country_iso.isalpha() and country_iso.isupper():
        return {"valid": True, "description": "Valid ISO 3166-1 alpha-2 code"}
    return {"valid": False, "description": "Invalid ISO 3166-1 alpha-2 format"}