def process(*args):
    ia, ta, ca, total = map(float, args)
    diff = abs((ia + ta + ca) - total)
    threshold = total * 0.05 if total != 0 else 1.0
    valid = diff <= threshold
    return {"valid": valid, "description": f"Approx check: components sum to {valid}"}