def process(*args):
    revenue = args[0] if args else 0
    valid = isinstance(revenue, (int, float)) and revenue >= 0
    return {"valid": valid, "description": "Revenue is non-negative" if valid else "Revenue must be non-negative"}