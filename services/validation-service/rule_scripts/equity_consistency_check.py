import math

def process(*args):
    assets, liabilities, equity = args
    expected_equity = assets - liabilities
    tol = max(0.01, abs(expected_equity) * 0.001)
    valid = math.isclose(expected_equity, equity, abs_tol=tol)
    desc = f"Equity {equity:.2f} vs (Assets {assets:.2f} - Liabilities {liabilities:.2f} = {expected_equity:.2f})"
    return {"valid": valid, "description": desc}