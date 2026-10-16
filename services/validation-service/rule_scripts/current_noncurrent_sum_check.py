def process(*args):
    try:
        nc, c, total = args
        valid = (nc + c) == total
        desc = "Sum matches total_assets" if valid else f"Expected {nc + c}, got {total}"
    except Exception as e:
        valid = False
        desc = f"Error: {e}"
    return {"valid": valid, "description": desc}