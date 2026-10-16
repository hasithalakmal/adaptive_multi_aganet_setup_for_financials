def process(*args):
    rev,grossp=args
    try:
        rev=float(rev);grossp=float(grossp)
        valid=grossp<=rev
        desc="gross profit exceeds revenue" if not valid else "valid"
    except Exception:
        valid=False;desc="invalid input types"
    return {"valid":valid,"description":desc}
