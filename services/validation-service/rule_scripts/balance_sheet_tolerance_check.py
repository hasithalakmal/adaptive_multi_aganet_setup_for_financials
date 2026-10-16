def process(*args):
    ta, ca, inv, rec, cash, tl, eq = args
    tol = max(1e-6, 0.01 * (ta if ta else 1))
    lhs = ca + inv + rec + cash
    rhs = tl + eq
    ok1 = abs(ta - lhs) <= tol
    ok2 = abs(rhs - ta) <= tol
    if ok1 and ok2:
        return {"valid": True, "description": "Balance sheet totals within tolerance"}
    msgs = []
    if not ok1:
        msgs.append(f"total_assets ({ta}) != sum of assets ({lhs})")
    if not ok2:
        msgs.append(f"liabilities+equity ({rhs}) != total_assets ({ta})")
    return {"valid": False, "description": "; ".join(msgs)}