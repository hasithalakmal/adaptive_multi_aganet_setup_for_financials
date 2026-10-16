def process(*args):
    companyname=args[0] if args else ''
    valid=bool(companyname) and len(companyname)>=3
    return {"valid":valid,"description":"Company name length >=3"}
