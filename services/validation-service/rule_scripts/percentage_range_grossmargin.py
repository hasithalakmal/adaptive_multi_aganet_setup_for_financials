def process(*args):
    gm=args[0] if args else None
    try:
        val=float(gm)
        ok=0<=val<=100
    except Exception:
        ok=False
    return {"valid":ok,"description":f"grossmarginpct must be between 0 and 100, got {gm}"}