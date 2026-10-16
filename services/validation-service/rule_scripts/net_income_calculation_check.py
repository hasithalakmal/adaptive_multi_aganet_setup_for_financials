def process(*args):
    op, interest, pretax, rate, net = args
    try:
        exp = op + interest - pretax + pretax*rate/100
        ok = abs(exp-net) < 1e-6
        return {"valid": ok, "description": f"Net income {'matches' if ok else 'does not match'} expected value {exp:.2f}"}
    except Exception:
        return {"valid": False, "description": "Invalid input values"}
