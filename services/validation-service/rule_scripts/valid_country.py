def process(*args):
    country=args[0]
    if isinstance(country,str) and len(country)==2 and country.isupper() and country in {"US","CA","GB","FR","DE","JP","CN","RU","AU","BR"}:
        return {"valid":True,"description":""}
    return {"valid":False,"description":"Invalid ISO 3166-1 alpha-2 code"}
