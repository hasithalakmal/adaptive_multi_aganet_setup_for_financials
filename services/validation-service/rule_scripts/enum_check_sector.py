def process(*args):
    sector = args[0] if args else None
    allowed = {'Technology','Healthcare','Finance','Energy','Retail'}
    if isinstance(sector,str) and sector in allowed:
        return {"valid":True,"description":"Sector is allowed."}
    return {"valid":False,"description":"Sector must be one of: {}.".format(", ".join(sorted(allowed)))}