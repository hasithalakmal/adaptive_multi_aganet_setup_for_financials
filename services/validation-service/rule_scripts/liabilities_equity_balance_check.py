def process(*args):
    try:
        total_assets, total_liabilities, shareholders_equity, minority_interest = args
        expected = total_liabilities + shareholders_equity + minority_interest
        if isinstance(total_assets, (int, float)) and isinstance(expected, (int, float)):
            valid = abs(total_assets - expected) < 1e-6
            desc = "Balance check passed" if valid else f"Total assets {total_assets} != liabilities+equity+minority {expected}"
        else:
            valid = False
            desc = "All inputs must be numeric"
    except Exception as e:
        valid = False
        desc = f"Error: {e}"
    return {"valid": valid, "description": desc}
