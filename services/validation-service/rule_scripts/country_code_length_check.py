def process(*args):
    country=args[0]
    if isinstance(country,str) and len(country)==2 and country.isalpha():
        return {"valid":True,"description":"Country code valid"}
    return {"valid":False,"description":"Country code must be 2-letter ISO code"}
