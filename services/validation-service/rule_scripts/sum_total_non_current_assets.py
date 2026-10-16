def process(*args):
    comps=args[:6]
    total=args[6] if len(args)>6 else None
    try:
        s=sum(float(c) for c in comps)
        t=float(total) if total is not None else None
        valid=abs(s-t)<1e-6 if t is not None else False
        desc="valid" if valid else f"sum {s} != total {t}"
    except Exception as e:
        valid=False
        desc=str(e)
    return {"valid":valid,"description":desc}