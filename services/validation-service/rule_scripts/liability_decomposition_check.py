def process(*args):
    if len(args)!=4:
        return {"valid":False,"description":"Expected 4 arguments"}
    total, lt, st, cur=args
    try:
        total=float(total); lt=float(lt); st=float(st); cur=float(cur)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    diff=abs(total-(lt+st+cur))
    # tolerance: 0.1% of total or absolute 0.01
    tol=max(0.001*abs(total),0.01)
    if diff<=tol:
        return {"valid":True,"description":"Liabilities decompose correctly"}
    return {"valid":False,"description":f"Total liabilities {total} != sum {lt+st+cur} (diff {diff:.2f})"}