def process(*args):
    payout=args[0]
    try:
        val=float(payout)
        valid=0<=val<=1
    except Exception:
        valid=False
    return {'valid':valid,'description':'payout between 0 and 1'}