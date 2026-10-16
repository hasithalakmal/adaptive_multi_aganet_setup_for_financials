import re

def process(sector_code):
    if not isinstance(sector_code, str) or not re.fullmatch(r'\d{4,6}', sector_code):
        return {"valid": False, "description": "sector_code must be a string of 4-6 digits"}
    return {"valid": True, "description": "sector_code is a valid industry sector code"}