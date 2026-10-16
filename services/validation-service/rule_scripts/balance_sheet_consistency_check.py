def process(*args):
    try:
        total_assets, total_liabilities, shareholders_equity = args
        diff = total_assets - (total_liabilities + shareholders_equity)
        tolerance = 1e-2
        valid = abs(diff) <= tolerance
        desc = "balanced" if valid else f"unbalanced: diff={diff:.2f}"
    except Exception as e:
        valid = False
        desc = f"error: {e}"
    return {"valid": valid, "description": desc}