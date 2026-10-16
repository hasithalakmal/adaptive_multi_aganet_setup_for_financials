def process(*args):
    try:
        val=float(args[0])
        ok=val>0
    except Exception:
        ok=False
    return {"valid":ok,"description": "basic_earnings_per_share must be a positive number"}