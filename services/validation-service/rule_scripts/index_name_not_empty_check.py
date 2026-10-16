def process(*args):
    idx=args[0]
    if isinstance(idx,str):
        valid=bool(idx.strip())
    else:
        valid=bool(idx)
    return {"valid":valid,"description":"Index must not be empty"}