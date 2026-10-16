def process(*args):
    stb, trade, other = (float(x) if x is not None else 0.0 for x in args)
    total = stb + trade + other
    return {"valid": abs(total) < 1e-6 if len(args) == 3 else False, "description": "Check sum of current liabilities components"}