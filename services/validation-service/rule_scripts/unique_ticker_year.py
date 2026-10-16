_seen=set()

def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments: ticker, year"}
    ticker,year=args
    key=(ticker,year)
    if key in _seen:
        return {"valid":False,"description":"Duplicate ticker-year pair"}
    _seen.add(key)
    return {"valid":True,"description":"Unique ticker-year pair"}
