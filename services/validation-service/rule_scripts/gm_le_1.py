def process(*args):
    gm=args[0] if args else None
    try:
        val=float(gm)
        valid=0<=val<=1
    except Exception:
        valid=False
    return {"valid":valid,"description":f"gm={gm} within [0,1]"}
