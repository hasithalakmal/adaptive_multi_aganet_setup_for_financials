def process(*args):
    payout=args[0]
    try:
        val=float(payout)
    except Exception:
        return{"valid":False,"description":"payout not numeric"}
    if 0<=val<=1:
        return{"valid":True,"description":""}
    return{"valid":False,"description":"payout out of range 0-1"}