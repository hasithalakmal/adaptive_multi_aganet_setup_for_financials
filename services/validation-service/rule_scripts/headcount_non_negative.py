def process(*args):
    headcount=args[0] if args else None
    valid=isinstance(headcount,int) and headcount>=0
    desc="headcount must be a non‑negative integer" if not valid else ""
    return {"valid":valid,"description":desc}