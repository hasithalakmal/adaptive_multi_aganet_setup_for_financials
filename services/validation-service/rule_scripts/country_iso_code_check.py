import re

def process(*args):
    country = args[0] if args else ''
    valid = False
    if isinstance(country, str):
        country = country.strip().upper()
        if re.fullmatch(r'[A-Z]{2,3}', country):
            # simple heuristic: allow known common codes and generic length check
            common = {'US','USA','GB','GBR','CA','CAN','FR','FRA','DE','DEU'}
            valid = country in common or len(country) in (2,3)
    return {"valid": valid, "description": "ISO‑3166‑1 alpha‑2/alpha‑3 country code"}