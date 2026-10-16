def process(*args):
    country_iso=args[0]
    if isinstance(country_iso,str) and country_iso.isalpha() and len(country_iso) in (2,3):
        return {"valid":True,"description":"country_iso is valid"}
    return {"valid":False,"description":"country_iso must be 2 or 3 alphabetic characters"}