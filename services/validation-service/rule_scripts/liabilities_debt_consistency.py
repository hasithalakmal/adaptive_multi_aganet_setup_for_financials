def process(total_liabilities, current_liabilities, long_term_debt):
    if not all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in [total_liabilities, current_liabilities, long_term_debt]):
        return {"valid": False, "description": "Inputs must be numeric"}
    calculated = current_liabilities + long_term_debt
    tolerance = abs(total_liabilities) * 0.01 + 1
    valid = abs(total_liabilities - calculated) <= tolerance
    return {"valid": valid, "description": "total = current + long_term" if valid else "Mismatch: total != current + long_term"}