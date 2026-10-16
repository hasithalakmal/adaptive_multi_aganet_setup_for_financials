def process(shareholders_equity, minority_interest, total_liabilities, total_assets):
    lhs = shareholders_equity + minority_interest
    check_1 = abs(total_assets - (total_liabilities + shareholders_equity)) < 0.01
    check_2 = abs(total_assets - (total_liabilities + lhs)) < 0.01
    valid = check_1 or check_2
    if check_1:
        desc = "Balance sheet identity verified: Assets = Liabilities + Equity"
    elif check_2:
        desc = "Extended identity verified: Assets = Liabilities + Equity + Minority Interest"
    else:
        desc = f"Identity failed: Equity+MI={lhs:.2f}, Liabilities+Equity+MI={total_liabilities+lhs:.2f}, Assets={total_assets:.2f}"
    return {"valid": valid, "description": desc, "outputs": {"total_assets": total_assets}}