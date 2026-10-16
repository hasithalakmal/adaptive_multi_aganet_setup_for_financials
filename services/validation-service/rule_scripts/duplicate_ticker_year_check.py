seen=set()

def process(*args):
    ticker,year=args[:2]
    key=(ticker,year)
    if key in seen:
        return {"valid":False,"description":"Duplicate ticker-year combination detected"}
    seen.add(key)
    return {"valid":True,"description":"Unique ticker-year combination"}
