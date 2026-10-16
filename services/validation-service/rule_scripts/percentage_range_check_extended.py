def process(*args):
    if len(args) != 6:
        return {"valid": False, "description": "Expected 6 arguments"}
    payout, gm, om, nm, roe, roa = args
    def in_range(v, lo, hi):
        return isinstance(v, (int, float)) and lo <= v <= hi
    checks = [
        in_range(payout, 0, 1),
        in_range(gm, 0, 1),
        in_range(om, 0, 1),
        in_range(nm, 0, 1),
        in_range(roe, -1, 1),
        in_range(roa, -1, 1),
    ]
    if all(checks):
        return {"valid": True, "description": "All values within allowed ranges"}
    else:
        return {"valid": False, "description": "One or more values out of range"}