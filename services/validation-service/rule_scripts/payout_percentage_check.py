def process(*args):
    payout=args[0] if args else None
    try:
        val=float(payout)
        valid=0<=val<=100
        desc='payout within 0-100%' if valid else 'payout out of range (0-100)'
    except Exception:
        valid=False
        desc='payout not a number'
    return {"valid":valid,"description":desc}