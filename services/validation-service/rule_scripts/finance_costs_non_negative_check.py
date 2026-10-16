def process(*args):
    finance_costs=args[0]
    try:
        val=float(finance_costs)
    except Exception:
        return{"valid":False,"description":"not a number"}
    return{"valid":val>=0,"description":"non-negative"}