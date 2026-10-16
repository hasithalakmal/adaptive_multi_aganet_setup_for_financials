def process(*args):
    # Expect components and optional total as last arg
    if len(args) not in (3,4):
        return {"valid":False,"description":"Expected 3 or 4 arguments"}
    comps=args[:3]
    try:
        total=sum(float(c) for c in comps)
    except Exception:
        return {"valid":False,"description":"Non-numeric component values"}
    if len(args)==4:
        try:
            provided=float(args[3])
        except Exception:
            return {"valid":False,"description":"Non-numeric total value"}
        valid=abs(provided-total)<1e-6
        desc=f"Calculated sum={total}, provided total={provided}"
        return {"valid":valid,"description":desc}
    return {"valid":True,"description":f"Sum of components={total}"}