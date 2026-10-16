def process(*args):
    non_current, current, total = args

    def _parse(v):
        if v is None:
            return None
        if isinstance(v, (int, float)):
            return float(v)
        try:
            return float(str(v).replace(',', '').strip())
        except (ValueError, TypeError):
            return None

    a, b, t = _parse(non_current), _parse(current), _parse(total)
    if any(x is None for x in (a, b, t)):
        return {"valid": False, "description": "Missing/invalid numeric values"}
    tol = max(abs(t), 1.0) * 0.01
    ok = abs((a + b) - t) <= tol
    return {"valid": ok, "description": f"non_current({a}2)+current({b}) vs total({t}) within ±{tol:.2f}" if ok else f"Mismatch: sum={a + b}, total={t}, diff={abs((a + b) - t)}"}