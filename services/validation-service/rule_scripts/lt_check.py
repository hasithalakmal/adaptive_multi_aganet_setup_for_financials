def process(*args):
    a, b = [float(x) if x is not None else 0.0 for x in args[:2]]
    valid = a < b
    return {"valid": valid, "description": f"total_liabilities < shareholders_equity"}