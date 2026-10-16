def process(*args):
    country=args[0]
    allowed={'US','CA','MX','UK','FR'}
    if isinstance(country,str) and country.upper() in allowed:
        return{"valid":True,"description":"Country is allowed."}
    else:
        return{"valid":False,"description":"Country not allowed."}
