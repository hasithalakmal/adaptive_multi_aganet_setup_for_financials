def process(*args):
    try:
        payout=args[0]
        valid=0<=float(payout)<=1
    except Exception:
        valid=False
    return {"valid":valid,"description":"payout ratio must be between 0 and 1"}