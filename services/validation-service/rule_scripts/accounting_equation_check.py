import numbers

def process(*args):
    total_assets, total_liabilities, shareholders_equity, minority_interest = args
    values = [total_assets, total_liabilities, shareholders_equity, minority_interest]
    if any(not isinstance(v, numbers.Number) for v in values):
        return {"valid": False, "description": "Input values must be numeric."}
    lhs = total_assets
    rhs = total_liabilities + shareholders_equity + minority_interest
    if abs(lhs - rhs) < 1e-6:
        return {"valid": True, "description": "Accounting equation balances."}
    return {"valid": False, "description": f"Assets ({lhs}) != Liabilities ({total_liabilities}) + Equity ({shareholders_equity}) + Minority Interest ({minority_interest})."}