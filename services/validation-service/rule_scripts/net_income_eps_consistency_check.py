def process(*args):
    try:
        net_income, eps, shares = map(float, args)
        valid = abs(net_income - eps * shares) < 1e-6
    except Exception:
        valid = False
    return {"valid": valid, "description": "Net income equals EPS times shares"}
