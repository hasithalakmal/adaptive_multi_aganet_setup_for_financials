def process(*args):
    headcount = args[0]
    valid = isinstance(headcount, int) and not isinstance(headcount, bool) and headcount > 0
    return {"valid": valid, "description": "Headcount must be a positive integer"}