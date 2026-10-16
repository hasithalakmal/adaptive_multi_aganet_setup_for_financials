import re

def process(country):
    if not isinstance(country, str):
        return {"valid": False, "description": "Country is not a string"}
    if re.fullmatch(r"[A-Z]{2}", country):
        return {"valid": True, "description": "Valid ISO 3166-1 alpha-2 code"}
    if re.fullmatch(r"[A-Z]{3}", country):
        return {"valid": True, "description": "Valid ISO 3166-1 alpha-3 code"}
    return {"valid": False, "description": "Not a valid ISO 3166-1 alpha-2 or alpha-3 code"}