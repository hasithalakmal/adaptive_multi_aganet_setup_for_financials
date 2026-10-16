def process(total_assets, total_liabilities, total_equity):
    tolerance = 0.1
    try:
        r, l, e = float(total_assets), float(total_liabilities), float(total_equity)
        valid = abs(r - (l + e)) <= tolerance
    except (ValueError, TypeError):
        valid = False
    return {"valid": valid, "description": f"Total Assets ({total_assets}) != Total Liabilities ({total_liabilities}) + Total Equity ({total_equity}) within tolerance {tolerance}" if not valid else "Balance equation holds within tolerance"}