def process(*args):
    try:
        total_assets, total_liabilities, shareholders_equity = args
        # Allow small rounding differences
        diff = total_assets - (total_liabilities + shareholders_equity)
        valid = abs(diff) <= 0.01 * max(1, abs(total_assets))
        desc = "balanced" if valid else f"total_assets ({total_assets}) != total_liabilities + shareholders_equity ({total_liabilities + shareholders_equity})"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": str(e)}