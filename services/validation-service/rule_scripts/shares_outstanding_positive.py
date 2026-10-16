def process(*args):
    shares=args[0]
    try:
        val=float(shares)
        ok=val>0
        desc='valid' if ok else 'shares_outstanding_m must be > 0'
    except Exception:
        ok=False
        desc='shares_outstanding_m must be numeric'
    return {'valid':ok,'description':desc}