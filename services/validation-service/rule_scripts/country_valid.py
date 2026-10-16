import re
def process(*args):
    v = args[0] if len(args) > 0 else ''
    if isinstance(v, str) and len(v) == 2 and v.isalpha():
        return {"valid": True, "description": "Valid ISO alpha-2"}
    if isinstance(v, str) and len(v) == 3 and v.isalpha():
        return {"valid": True, "description": "Valid ISO alpha-3"}
    return {"valid": False, "description": "Not a valid ISO 3166-1 alpha-2 or alpha-3 country code"}