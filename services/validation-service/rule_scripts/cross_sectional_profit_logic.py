def process(ebitda_usd_m, ebit_usd_m, pretax_income_usd_m, interest_expense_usd_m):
    def ok(v):
        return v is not None and not (isinstance(v, float) and v != v)
    if not (ok(ebitda_usd_m) and ok(ebit_usd_m) and ok(pretax_income_usd_m)):
        return {"valid": False, "description": "Missing or invalid inputs"}
    e1, e2, p = ebitda_usd_m, ebit_usd_m, pretax_income_usd_m
    tol = 1e-9
    checks, msgs = [], []
    if e1 >= e2 - tol:
        checks.append(True)
    else:
        checks.append(False)
        msgs.append("EBITDA < EBIT")
    if e2 >= p - tol:
        checks.append(True)
    else:
        checks.append(False)
        msgs.append("EBIT < Pretax Income")
    valid = all(checks)
    desc = "Profit chain valid" if valid else "; ".join(msgs)
    return {"valid": valid, "description": desc}