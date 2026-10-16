def process(*args):
    ta, tl, te = args
    if any(x is None for x in (ta, tl, te)):
        return {"valid": False, "description": "Missing values"}
    rhs = tl + te
    tolerance = max(1.0, 0.01 * abs(ta))
    valid = abs(ta - rhs) <= tolerance
    return {
        "valid": valid,
        "description": (
            "Equation holds if |Assets - (Liabilities+Equity)| <= tolerance."
            if not valid
            else "Assets equals Liabilities + Equity."
        )
    }