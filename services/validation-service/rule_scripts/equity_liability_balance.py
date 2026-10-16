def process(total_assets, total_liabilities, shareholders_equity, minority_interest):
    if total_assets is None or total_liabilities is None:
        return {"valid": False, "description": "Missing data"}
    if shareholders_equity is None: shareholders_equity = 0
    if minority_interest is None: minority_interest = 0
    rhs = total_liabilities + shareholders_equity + minority_interest
    tol = max(1.0, abs(total_assets) * 0.01)
    ok = abs(total_assets - rhs) <= tol
    desc = f"Balanced: diff={abs(total_assets-rhs):.2f}" if ok else f"Mismatch: assets={total_assets}, liab+equity={rhs}, diff={abs(total_assets-rhs):.2f}"
    return {"valid": ok, "description": desc}