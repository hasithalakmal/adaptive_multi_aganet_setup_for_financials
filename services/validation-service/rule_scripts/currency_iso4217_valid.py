import re

def process(*args):
    code = str(args[0]).upper().strip()
    if re.fullmatch(r'[A-Z]{3}', code):
        return {"valid": True, "description": f"{code} is a valid ISO 4217 3-letter code"}
    else:
        return {"valid": False, "description": f"{code} is not a valid ISO 4217 3-letter code"}