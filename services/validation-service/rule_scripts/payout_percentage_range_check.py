def process(*args):
    payout=args[0] if args else None
    try:
        val=float(payout)
        ok=0<=val<=1
        desc='payout within 0-1' if ok else 'payout out of range'
    except Exception:
        ok=False
        desc='invalid payout value'
    return {'valid':ok,'description':desc}
