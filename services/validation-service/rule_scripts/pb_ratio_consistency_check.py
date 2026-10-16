def process(*args):
    pb_ratio, marketcap = args
    try:
        pb = float(pb_ratio)
        mc = float(marketcap)
        valid = pb > 0 and mc > 0 and pb < mc * 10  # heuristic: pb not absurdly high
        desc = "pb_ratio is consistent with marketcap" if valid else "pb_ratio out of expected range"
    except Exception:
        valid = False
        desc = "invalid numeric inputs"
    return {"valid": valid, "description": desc}