def process(total_non_current_assets, total_current_assets, total_assets):
    for v in (total_non_current_assets, total_current_assets, total_assets):
        if not isinstance(v, (int, float)) or v is None:
            return {"valid": False, "description": "All fields must be numeric."}
    diff = abs((total_non_current_assets + total_current_assets) - total_assets)
    tol = max(1e-6, 1e-6 * abs(total_assets))
    valid = diff <= tol
    desc = (f"Non-current + current assets match total within ${tol:,.2f} tolerance.") if valid else \
           f"Component sum ${ total_non_current_assets + total_current_assets:,.2f} differs from total ${total_assets:,.2f} by ${diff:,.2f}."
    return {"valid": valid, "description": desc}