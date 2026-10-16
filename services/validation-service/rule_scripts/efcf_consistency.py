def process(ebitda_usd_m, ebit_usd_m, interest_expense_usd_m):
    try:
        e, ei, ie = float(ebitda_usd_m), float(ebit_usd_m), float(interest_expense_usd_m)
        expected = e + ie
        diff = abs(e - expected)
        tol = max(1.0, abs(expected) * 0.05)
        valid = diff <= tol
        desc = f"EBITDA ({e}) vs EBIT+Interest ({expected})" + ("" if valid else f" diff {diff}")
        return {"valid": valid, "description": desc}
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid numeric input"}