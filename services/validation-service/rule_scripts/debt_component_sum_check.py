def process(*args):
    total_liable, cur_liab, long_debt, short_debt = args
    def is_valid(x):
        return isinstance(x, (int, float)) and x is not None
    if not all(is_valid(v) for v in args):
        return {"valid": False, "description": "One or more values are missing or not numeric"}
    if long_debt <= 0 or short_debt <= 0:
        return {"valid": True, "description": "Debt components are zero, check passed"}
    calculated = cur_liab + long_debt + short_debt
    if total_liable >= calculated:
        return {"valid": True, "description": "Total liabilities meets or exceeds the sum of components"}
    return {"valid": False, "description": "Total liabilities less than the sum of components"}
