def process(*args):
    try:
        sales = args[0]
        valid = isinstance(sales, (int, float)) and sales > 0
        desc = "sales > 0" if valid else "sales must be a positive number"
    except Exception:
        valid = False
        desc = "invalid input"
    return {"valid": valid, "description": desc}
