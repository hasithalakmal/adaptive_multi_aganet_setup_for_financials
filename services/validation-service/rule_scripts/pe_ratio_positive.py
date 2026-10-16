def process(*args):
    pe=args[0]
    try:
        val=float(pe)
        ok=val>0
    except Exception:
        ok=False
    return {"valid":ok,"description":"PE ratio must be a positive number"}