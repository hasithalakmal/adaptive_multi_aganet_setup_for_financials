def process(*args):
    tnc, tc, tl = args
    valid = (tnc is not None) and (tc is not None) and (tl is not None) and abs((tnc + tc) - tl) < 0.01
    desc = "total_liabilities equals sum of non-current and current liabilities" if valid else "Mismatch in liability totals"
    return {"valid": valid, "description": desc}