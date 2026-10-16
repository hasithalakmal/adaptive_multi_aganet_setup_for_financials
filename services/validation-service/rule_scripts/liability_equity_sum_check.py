def process(*args):
    total_liabilities, shareholders_equity, retained_earnings, minority_interest = args
    lhs = shareholders_equity + retained_earnings + minority_interest
    rhs = total_liabilities + shareholders_equity
    if abs(lhs - rhs) < 1e-9:
        return {"valid": True, "description": "Sum matches"}
    else:
        return {"valid": False, "description": f"Expected {rhs} but got {lhs}"}
