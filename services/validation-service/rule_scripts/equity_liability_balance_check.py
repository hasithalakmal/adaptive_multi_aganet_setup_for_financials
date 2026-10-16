def process(total_assets, total_liabilities, shareholders_equity, minority_interest):
    try:
        assets = float(total_assets)
        liabilities = float(total_liabilities)
        equity = float(shareholders_equity)
        minority = float(minority_interest)
        total = liabilities + equity + minority
        if abs(total - assets) <= abs(assets) * 0.01:
            valid = True
            desc = f"Total liabilities + equity + minority ({total:,.2f}) matches total assets ({assets:,.2f}) within 1% tolerance."
        else:
            valid = False
            diff = total - assets
            desc = f"Total liabilities + equity + minority ({total:,.2f}) does not match total assets ({assets:,.2f}). Difference: {diff:,.2f}"
    except (TypeError, ValueError):
        valid = False
        desc = "Input values could not be converted to numeric values for validation."
    return {"valid": valid, "description": desc}