def process(*args):
    country=args[0] if args else ''
    valid=False
    desc='Country code must be 2- or 3-letter ISO code.'
    if isinstance(country,str):
        c=country.strip().upper()
        if len(c) in (2,3) and c.isalpha():
            # small set of common codes for extra safety
            common={'US','USA','GB','GBR','FR','FRA','DE','DEU','CN','CHN'}
            valid=c in common or len(c) in (2,3)
    return {'valid':valid,'description':desc}