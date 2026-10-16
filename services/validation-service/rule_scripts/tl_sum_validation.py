import math


def process(total_non_current_liabilities, total_current_liabilities, total_liabilities):
    if not all(isinstance(x, (int, float)) for x in (total_non_current_liabilities, total_current_liabilities, total_liabilities)):
        return {"valid": False, "description": "All inputs must be numeric."}
    sum_liab = total_non_current_liabilities + total_current_liabilities
    tolerance = max(1.0, 0.01 * abs(total_liabilities))
    valid = math.isclose(sum_liab, total_liabilities, abs_tol=tolerance)
    return {"valid": valid, "description": "Non-current and current liabilities sum to total liabilities within tolerance." if valid else "Sum of non-current and current liabilities does not match total liabilities."}