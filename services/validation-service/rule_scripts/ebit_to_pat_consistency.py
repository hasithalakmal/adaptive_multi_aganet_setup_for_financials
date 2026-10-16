def process(*args):
    pbit, fc, pbt, tc, pat = args
    pbit, fc, pbt, tc, pat = [x if x is not None else 0 for x in [pbit, fc, pbt, tc, pat]]
    tpbt = pbit - fc
    tpat = pbt - tc
    desc = "PBT and PAT are consistent"
    if abs(pbt - tpbt) > 0.5 or abs(pat - tpat) > 0.5:
        desc = "Arithmetic inconsistency in income statement waterfall"
        return {"valid": False, "description": desc}
    return {"valid": True, "description": desc}