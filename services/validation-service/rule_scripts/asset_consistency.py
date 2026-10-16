def process(*args):
    ca, ta = args
    if ca is None or ta is None:
        return {"valid": False, "description": "Missing values"}
    if ca <= ta:
        return {"valid": True, "description": "Current Assets <= Total Assets"}
    return {"valid": False, "description": "Current Assets > Total Assets"}