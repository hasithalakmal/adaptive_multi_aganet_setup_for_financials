import re
def process(nation):
    if nation is None:
        return {"valid": False, "description": "Empty nation"}
    n = str(nation).strip().upper()
    # Valid: 2-letter alpha (ISO), 3-letter alpha (ISO), or a non-empty string up to 40 chars resembling a name
    if re.fullmatch(r"[A-Z]{2}", n):
        return {"valid": True, "description": "Valid 2-letter code"}
    if re.fullmatch(r"[A-Z]{3}", n):
        return {"valid": True, "description": "Valid 3-letter code"}
    if re.fullmatch(r"[A-Z .,/&'()+-]{3,40}", n):
        return {"valid": True, "description": "Valid country name"}
    return {"valid": False, "description": "Unrecognized country code or name"}