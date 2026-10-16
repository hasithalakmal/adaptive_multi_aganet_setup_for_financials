def process(*args):
    grossprofit, sales, grossmarginpct = args
    try:
        calc = grossprofit / sales if sales else None
        valid = calc is not None and abs(grossmarginpct - calc) < 1e-6
    except Exception:
        valid = False
    return {"valid": valid, "description": "grossmarginpct matches grossprofit/sales"}