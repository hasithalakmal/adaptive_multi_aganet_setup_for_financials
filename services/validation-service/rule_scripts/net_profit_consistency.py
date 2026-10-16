def process(*args):
    pbt, tc, pat = args
    expected = pbt - tc
    if abs(pat - expected) < 0.01:
        return {"valid": True, "description": "Profit after tax is consistent."
    return {"valid": False, "description": "Mismatch between PBT, tax, and PAT."}