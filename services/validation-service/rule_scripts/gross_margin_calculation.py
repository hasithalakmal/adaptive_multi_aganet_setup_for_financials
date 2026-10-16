def process(*args):
    gp, sales, gmp = args
    if not all(isinstance(x, (int, float)) for x in args) or sales == 0:
        return {"valid": False, "description": "Invalid numeric inputs or zero sales"}
    expected = (gp / sales) * 100
    valid = abs(expected - gmp) <= 0.1
    description = f"Expected gross margin {expected:.2f}%, got {gmp:.2f}%"
    return {"valid": valid, "description": description}