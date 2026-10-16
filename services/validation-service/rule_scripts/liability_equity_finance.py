def process(*args):
    assets, liabilities, equity = args
    total = liabilities + equity
    valid = abs(total - assets) < 0.01
    if valid:
        desc = "Liabilities + Equity equals Total Assets."
    else:
        desc = f"Mismatch: Assets={assets}, Liab+Eq={total}"
    return {"valid": valid, "description": desc}