def process(*args):
    long_term, deferred, other, total = args
    try:
        lt=float(long_term); df=float(deferred); ot=float(other); tot=float(total)
    except Exception:
        return {"valid":False,"description":"non numeric input"}
    expected=lt+df+ot
    if abs(expected-tot)<=1e-6:
        return {"valid":True,"description":"values match"}
    else:
        return {"valid":False,"description":"mismatch: expected %s got %s"% (expected, tot)}