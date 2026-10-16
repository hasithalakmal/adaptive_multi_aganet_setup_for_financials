def process(current_assets, total_assets, current_liabilities, total_liabilities):
    ca = float(current_assets) if current_assets is not None else 0.0
    ta = float(total_assets) if total_assets is not None else 0.0
    cl = float(current_liabilities) if current_liabilities is not None else 0.0
    tl = float(total_liabilities) if total_liabilities is not None else 0.0
    valid = ca <= ta and cl <= tl
    desc = "Valid" if valid else f"Current Assets ({ca}) > Total Assets ({ta}) or Current Liabilities ({cl}) > Total Liabilities ({tl})"
    return {"valid": valid, "description": desc}
