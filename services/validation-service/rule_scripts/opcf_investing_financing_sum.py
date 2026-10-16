import math

def process(*args):
    o, i, f = (args + (0, 0, 0))[:3]
    o = 0 if o is None else o
    i = 0 if i is None else i
    f = 0 if f is None else f
    total = o + i + f
    valid = abs(total) < 1.0
    desc = f"Operating ({o}), Investing ({i}), Financing ({f}) sum to {total}"
    return {"valid": valid, "description": desc}