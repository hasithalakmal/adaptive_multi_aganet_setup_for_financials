def process(*args):
    iso=args[0]
    if isinstance(iso,str) and len(iso)==3 and iso.isalpha():
        return {"valid":True,"description":""}
    return {"valid":False,"description":"Country ISO code must be 3 alphabetic characters"}
