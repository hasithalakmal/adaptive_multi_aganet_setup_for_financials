def process(*args):
    ebitda=args[0] if args else None
    try:
        val=float(ebitda)
        valid=val>0
    except Exception:
        valid=False
    return {"valid":valid,"description":"EBITDA must be positive"}
