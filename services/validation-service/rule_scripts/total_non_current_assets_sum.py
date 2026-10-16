def process(*args):
    components = args if args else [0.0]
    total = sum(float(x) if x is not None else 0.0 for x in components)
    valid = len(components) > 0
    return {"valid": valid, "description": f"Calculated total non-current assets: {total}"}