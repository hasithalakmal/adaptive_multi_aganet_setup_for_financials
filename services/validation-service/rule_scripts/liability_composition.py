import math
def process(total_liabilities, long_term_debt, short_term_debt):
    if total_liabilities is None or long_term_debt is None or short_term_debt is None:
        return {"valid": False, "description": "Required fields are missing."}
    try:
        total_liabilities = float(total_liabilities)
        long_term_debt = float(long_term_debt)
        short_term_debt = float(short_term_debt)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Input fields must be numeric."}
    expected_total = long_term_debt + short_term_debt
    tolerance = max(0.01, abs(expected_total) * 1e-6)
    is_valid = math.isclose(total_liabilities, expected_total, abs_tol=tolerance)
    description = "Total liabilities {} match the sum of long-term and short-term debt.".format("successfully" if is_valid else "do not")
    return {"valid": is_valid, "description": description}