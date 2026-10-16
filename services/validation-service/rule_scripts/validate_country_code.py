import re

def process(country):
    if not country:
        return {"valid": False, "description": "Country is required"}
    c = str(country).upper().strip()
    if re.fullmatch(r"[A-Z]{2}", c):
        return {"valid": True, "description": f"Valid ISO 3166 alpha-2 code: {c}"}
    if re.fullmatch(r"[A-Z]{3}", c):
        return {"valid": True, "description": f"Valid ISO 3166 alpha-3 code: {c}"}
    return {"valid": False, "description": f"'{country}' is not a valid ISO 3166 alpha-2 or alpha-3 code"}