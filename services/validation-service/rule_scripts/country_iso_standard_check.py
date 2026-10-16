def process(country_iso):
    import re
    if isinstance(country_iso, str):
        alpha2 = bool(re.fullmatch(r'[A-Z]{2}', country_iso))
        alpha3 = bool(re.fullmatch(r'[A-Z]{3}', country_iso))
        if alpha2 or alpha3:
            return {"valid": True, "description": "Valid ISO 3166-1 alpha-" + ("2" if alpha2 else "3") + " code"}
    return {"valid": False, "description": "Invalid ISO 3166-1 alpha-2 or alpha-3 code"}