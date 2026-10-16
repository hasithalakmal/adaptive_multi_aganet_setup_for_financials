def process(pretax_income_usd_m, tax_expense_usd_m, net_income_usd_m):
    if None in [pretax_income_usd_m, tax_expense_usd_m, net_income_usd_m]:
        return {"valid": True, "description": "Missing data, skipped"}
    expected = pretax_income_usd_m - tax_expense_usd_m
    tol = max(1.0, abs(expected) * 0.02)
    valid = abs(net_income_usd_m - expected) <= tol
    desc = f"Net Income {net_income_usd_m:.2f} vs expected {expected:.2f} (Pretax {pretax_income_usd_m:.2f} - Tax {tax_expense_usd_m:.2f})"
    return {"valid": valid, "description": desc}