import threading
_lock=threading.Lock()
_seen=set()
def process(*args):
    ticker,year=args[:2]
    key=(ticker,year)
    with _lock:
        if key in _seen:
            return {"valid":False,"description":"Duplicate ticker for year"}
        _seen.add(key)
    return {"valid":True,"description":"Unique ticker for year"}