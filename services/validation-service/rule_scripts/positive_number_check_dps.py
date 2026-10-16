def process(*args):
    dps=args[0]
    try:
        val=float(dps)
        ok=val>0
    except Exception:
        ok=False
    return {'valid':ok,'description':"Dividend per share must be positive"}