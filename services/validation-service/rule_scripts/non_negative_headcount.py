def process(*args):
    headcount=args[0]
    try:
        val=float(headcount)
        valid=val>=0
    except Exception:
        valid=False
    return{"valid":valid,"description":"headcount must be non-negative"}
