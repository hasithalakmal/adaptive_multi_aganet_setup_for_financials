def process(*args):
    rev=args[0]
    try:
        val=float(rev)
    except Exception:
        return {"valid":False,"description":"Revenue is not a number"}
    return {"valid":val>=0,"description":"Revenue is non-negative"}