def process(*args):
    if len(args) != 3:
        return {"valid": False, "description": "Expected 3 arguments: total_assets, total_liabilities, total_equity"}
    total_assets, total_liabilities, total_equity = args
    try:
        valid = float(total_assets) == float(total_liabilities) + float(total_equity)
    except Exception:
        return {"valid": False, "description": "Non-numeric input"}
    desc = "Balanced" if valid else "total_assets does not equal total_liabilities + total_equity"
    return {"valid": valid, "description": desc}