def process(*args):
    gm=args[0] if args else None
    try:
        val=float(gm)
        valid=0<=val<=1
        desc="" if valid else "gm must be between 0 and 1"
    except Exception:
        valid=False
        desc="gm must be a number"
    return {"valid":valid,"description":desc}
