def process(*args):
    headcount=args[0] if args else None
    try:
        # Accept ints or numeric strings
        valid=int(headcount) if isinstance(headcount,str) else isinstance(headcount,int)
    except Exception:
        valid=False
    desc="headcount is a valid integer" if valid else "headcount must be an integer"
    return {"valid":valid,"description":desc}