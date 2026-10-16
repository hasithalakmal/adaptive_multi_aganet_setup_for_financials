def process(*args):
    rev=args[0] if args else None
    valid=False
    desc="Revenue must be a positive number"
    try:
        valid=float(rev)>0
    except Exception:
        valid=False
    return {"valid":valid,"description":desc}