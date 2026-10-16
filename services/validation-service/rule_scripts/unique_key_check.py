# simple uniqueness validator for ticker-year pairs
_seen=set()
def process(*args):
    ticker,year=args[:2]
    key=(ticker,year)
    if key in _seen:
        return {"valid":False,"description":"Duplicate ticker-year combination"}
    _seen.add(key)
    return {"valid":True,"description":"Unique ticker-year combination"}