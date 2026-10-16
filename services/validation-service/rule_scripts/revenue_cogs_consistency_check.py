def process(*args):
    revenue, cogs = args
    try:
        rev = float(revenue)
        c = float(cogs)
        valid = rev >= c
    except Exception:
        return {"valid": False, "description": "Invalid numeric values"}
    desc = "Revenue >= COGS" if valid else "Revenue less than COGS"
    return {"valid": valid, "description": desc}