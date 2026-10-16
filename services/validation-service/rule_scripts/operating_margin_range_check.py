def process(*args):
    try:
        om=args[0]
        valid=0<=float(om)<=1
    except Exception:
        valid=False
    return {"valid":valid,"description":"operating margin must be between 0 and 1 (0%–100%)"}