def process(*args):
    country=args[0] if args else ''
    if not isinstance(country,str):
        return {"valid":False,"description":"Input is not a string"}
    c=country.strip()
    # simple heuristics: 2 or 3 letter uppercase codes or common names
    codes={'US','CA','GB','FR','DE','JP','CN','IN','BR','AU'}
    names={'United States','Canada','United Kingdom','France','Germany','Japan','China','India','Brazil','Australia'}
    if c.upper() in codes or c.title() in names:
        return {"valid":True,"description":"Valid country"}
    if len(c)==2 and c.isalpha() and c.isupper():
        return {"valid":True,"description":"Valid 2‑letter code (heuristic)"}
    if len(c)==3 and c.isalpha() and c.isupper():
        return {"valid":True,"description":"Valid 3‑letter code (heuristic)"}
    return {"valid":False,"description":"Unrecognized country format"}