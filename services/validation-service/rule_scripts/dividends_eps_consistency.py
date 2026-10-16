def process(*args):
    dividends, eps = args
    try:
        d=float(dividends); e=float(eps)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if d>e:
        return {"valid":False,"description":"Dividends per share exceed basic EPS"}
    return {"valid":True,"description":"Dividends per share within basic EPS"}
