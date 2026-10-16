import math

def process(*args):
    if len(args)!=5:
        return {"valid":False,"description":"Expected 5 arguments"}
    total, intangible, tangible, current, cash = args
    try:
        total=float(total); intangible=float(intangible); tangible=float(tangible); current=float(current); cash=float(cash)
    except Exception:
        return {"valid":False,"description":"All inputs must be numeric"}
    summed=intangible+tangible+current+cash
    if math.isclose(total,summed,abs_tol=0.01):
        return {"valid":True,"description":"Assets decompose correctly"}
    else:
        return {"valid":False,"description":f"Total {total} != sum {summed}"}