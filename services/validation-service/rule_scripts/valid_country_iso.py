def process(*args):
    iso=args[0]
    valid=True
    desc=""
    if isinstance(iso,str) and len(iso)==2 and iso.isalpha() and iso.isupper():
        if iso not in {"US","GB","FR","DE","JP"}:
            valid=False
            desc="Invalid ISO code"
    else:
        valid=False
        desc="ISO code must be two uppercase letters"
    return {"valid":valid,"description":desc}
