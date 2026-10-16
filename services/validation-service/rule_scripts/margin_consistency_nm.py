def process(rev, netinc, nm):
    if rev is None or rev == 0 or netinc is None or nm is None:
        return {"valid": False, "description": "Missing or zero revenue/net income"}
    expected = netinc / rev * 100
    tol = max(abs(expected) * 0.01, 0.1)  # 1% relative or 0.1pp absolute
    valid = abs(nm - expected) <= tol
    desc = f"{'.4f' % nm} vs expected {expected:.4f} (tol {tol:.4f})"
    return {"valid": valid, "description": desc}