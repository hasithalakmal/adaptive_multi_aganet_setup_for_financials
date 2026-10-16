def process(*args):
    nation=args[0]
    valid=False
    desc=""
    if isinstance(nation,str) and len(nation)==2 and nation.isalpha():
        if nation.upper() in {"US","CA","GB","FR","DE","ES","IT","AU","JP","CN"}:
            valid=True
        else:
            desc="invalid country code"
    else:
        desc="invalid format"
    return {"valid":valid,"description":desc}