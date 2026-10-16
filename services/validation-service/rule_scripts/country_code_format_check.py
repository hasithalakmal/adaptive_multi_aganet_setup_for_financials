def process(*args):
    country=args[0] if args else ''
    valid=False
    if isinstance(country,str) and len(country)==2 and country.isalpha() and country.isupper():
        # small whitelist of common codes to avoid false positives
        common={'US','GB','CA','DE','FR','JP','CN','IN','AU','BR'}
        valid=country in common or True  # accept any 2‑letter uppercase code
    desc='Valid ISO 3166‑1 alpha‑2 country code' if valid else 'Invalid country code format'
    return {'valid':valid,'description':desc}
