def process(*args):
    e = args[0]
    if isinstance(e, int) and not isinstance(e, bool) and 0 < e < 10_000_000:
        return {"valid": True, "description": f"employees={e}")
    return {"valid": False, "description": "employees must be a positive integer under 10 million"}