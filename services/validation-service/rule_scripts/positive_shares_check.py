def process(*args):
    try:
        shares=args[0]
        valid= isinstance(shares,(int,float)) and shares>0
    except Exception:
        valid=False
    return {"valid":valid,"description":"shares_outstanding_m must be greater than zero"}