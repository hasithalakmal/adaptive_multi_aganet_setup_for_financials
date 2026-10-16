def process(*args):
    # args: fixed, intangible, rou, invest_prop, invest_assoc, other, total
    if len(args) != 7:
        return {"valid": False, "description": "Expected 7 arguments"}
    try:
        values = [float(x) for x in args]
    except Exception:
        return {"valid": False, "description": "Non-numeric input"}
    expected = sum(values[:6])
    actual = values[6]
    if abs(expected - actual) < 1e-6:
        return {"valid": True, "description": "Sum matches total"}
    else:
        return {"valid": False, "description": f"Expected {expected}, got {actual}"}
