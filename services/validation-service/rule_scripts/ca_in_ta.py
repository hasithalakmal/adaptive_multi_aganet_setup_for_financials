def process(*args):
    ca, ta = args[0], args[1]
    valid = ca <= ta
    return {"valid": valid, "description": "Current Assets must be less than or equal to Total Assets"}