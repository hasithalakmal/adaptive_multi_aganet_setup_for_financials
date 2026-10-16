import re

def process(*args):
    iso = args[0] if args else None
    valid = isinstance(iso, str) and len(iso)==2 and iso.isupper() and re.fullmatch(r'[A-Z]{2}', iso) is not None
    # small whitelist of obviously invalid patterns (e.g., numeric) not needed
    desc = "Valid ISO 3166-1 alpha‑2 code" if valid else "Invalid country ISO code"
    return {"valid": valid, "description": desc}
