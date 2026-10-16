def process(country_iso):
    import re
    if not isinstance(country_iso, str):
        return {"valid": False, "description": "Country code must be a string"}
    code = country_iso.strip().upper()
    if re.fullmatch(r'[A-Z]{2}', code):
        return {"valid": True, "description": "Valid ISO 3166-1 alpha-2 code"}
    return {"valid": False, "description": "Invalid ISO 3166-1 alpha-2 format"}