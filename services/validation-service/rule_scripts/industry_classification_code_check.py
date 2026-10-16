def process(*args):
    industry=args[0]
    if isinstance(industry,str) and industry.isdigit() and len(industry)==6:
        return {"valid":True,"description":"Valid NAICS code"}
    return {"valid":False,"description":"Invalid NAICS code"}
