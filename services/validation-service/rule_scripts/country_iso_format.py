import re

def process(*args):
    iso = args[0] if args else None
    valid = isinstance(iso, str) and len(iso)==2 and iso.isalpha() and iso.isupper()
    return {"valid": valid, "description": "ISO code must be 2 uppercase letters"}