import math


def process(*args):
    grossprofit, sales, grossmarginpct = args
    if None in (grossprofit, sales, grossmarginpct) or sales == 0:
        return {"valid": False, "description": "Missing values or zero sales"}
    expected = (grossprofit / sales) * 100
    if math.isclose(expected, grossmarginpct, abs_tol=0.01):
        return {"valid": True, "description": "Gross margin consistent"}
    return {"valid": False, "description": f"Expected {expected:.4f}, got {grossmarginpct}"}