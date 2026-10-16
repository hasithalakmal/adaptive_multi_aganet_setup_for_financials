def process(*args):
    comps=args[:-1]
    total=args[-1] if args else 0
    try:
        s=sum(float(c) for c in comps)
        t=float(total)
        valid=abs(s-t)<1e-6
        desc=f"Sum={s}, Expected={t}, Valid={valid}"
    except Exception as e:
        valid=False
        desc=str(e)
    return {"valid":valid,"description":desc}