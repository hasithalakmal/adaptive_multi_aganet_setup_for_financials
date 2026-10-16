def process(total_assets, total_liabilities, shareholders_equity, minority_interest):
    if any(v is None for v in [total_assets, total_liabilities, shareholders_equity, minority_interest]):
        return {"valid": False, "description": "Missing input values"}
    try:
        a = float(total_assets)
        l = float(total_liabilities)
        se = float(shareholders_equity)
        mi = float(minority_interest)
        diff = abs(a - (se + l + mi))
        if a == 0:
            valid = diff < 1e-9
        else:
            valid = (diff / abs(a)) < 0.01
        desc = f"Assets {a} vs Liab+Equity {se+l+mi} (diff {diff:.4f})"
        valid_bool = valid
        return {"valid": valid_bool, "description": desc}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Cannot convert inputs to numeric"}