def process(*args):
    try:
        payout = float(args[0])
        valid = 0 <= payout <= 1
        desc = "Payout ratio must be between 0 and 1" if valid else "Payout ratio out of range"
    except Exception:
        valid = False
        desc = "Invalid payout value"
    return {"valid": valid, "description": desc}
