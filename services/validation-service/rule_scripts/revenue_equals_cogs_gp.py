def process(*args):
    revenue, cogs, gp = args
    eps = 1e-6
    valid = abs(revenue - (cogs + gp)) < eps
    return {"valid": valid, "description": f"revenue equals cogs + gross profit"}