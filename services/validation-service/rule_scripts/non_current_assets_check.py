def process(*args):
    # args may be [total, components...] or just components
    if len(args)==7:
        total, comps = args[0], args[1:]
    else:
        total, comps = None, args
    try:
        comp_sum = sum(float(c) for c in comps if c is not None)
    except Exception:
        return {"valid":False,"description":"Non‑numeric component value"}
    if total is None:
        return {"valid":True,"description":"Components summed"}
    try:
        total_val = float(total)
    except Exception:
        return {"valid":False,"description":"Total not numeric"}
    valid = abs(total_val - comp_sum) < 1e-6
    desc = "Matches" if valid else f"Expected {comp_sum}, got {total_val}"
    return {"valid":valid,"description":desc}
