import re
def process(*args):
    country=args[0] if args else None
    valid=False
    if isinstance(country,str):
        # ISO‑3166 alpha‑2: two uppercase letters, not all digits, simple heuristic
        if re.fullmatch(r'[A-Z]{2}', country.strip().upper()):
            valid=True
    desc='Valid ISO‑3166 alpha‑2 country code' if valid else 'Invalid country code; must be two uppercase letters (e.g., US)'
    return {'valid':valid,'description':desc}