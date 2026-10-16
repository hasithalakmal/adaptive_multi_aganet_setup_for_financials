def process(*args):
    eps_basic, net_income, shares = args
    try:
        calc = net_income / shares if shares else None
    except Exception:
        calc = None
    if calc is None or eps_basic is None:
        return {"valid": False, "description": "Invalid input or division by zero"}
    valid = abs(eps_basic - calc) < 1e-6
    return {"valid": valid, "description": "EPS basic matches calculation" if valid else "Mismatch"}