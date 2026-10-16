import math
def process(*args):
    current, inv, rec, cash = args
    valid = False
    desc = "One or more inputs are missing or non-numeric"
    try:
        floats = [float(v) for v in args]
        if all(math.isfinite(v) for v in floats):
            left = floats[0]
            right = floats[1] + floats[2] + (floats[3] if floats[3] else 0)
            valid = left >= right
            if valid:
                desc = "Current assets cover the sum of inventory, receivables, and cash"
            else:
                desc = f"Current assets ({left}) are less than the sum of components ({right})"
    except (TypeError, ValueError):
        pass
    return {"valid": valid, "description": desc}