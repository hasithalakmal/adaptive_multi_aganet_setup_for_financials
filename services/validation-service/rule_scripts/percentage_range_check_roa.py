def process(*args):
    try:
        roa=args[0]
        val=float(roa)
        ok=0<=val<=100
    except Exception:
        ok=False
    return {"valid":ok,"description":"ROA must be between 0 and 100 percent"}