import math

def process(long_term_borrowings, deferred_tax_liabilities, other_non_current_liabilities, total_non_current_liabilities):
    def is_num(v):
        return isinstance(v, (int, float)) and not isinstance(v, bool)

    if not all(is_num(x) for x in [long_term_borrowings, deferred_tax_liabilities, other_non_current_liabilities, total_non_current_liabilities]):
        return {"valid": False, "description": "All input fields must be numeric"}

    expected = round(total_non_current_liabilities, 2)
    calculated = round(long_term_borrowings + deferred_tax_liabilities + other_non_current_liabilities, 2)

    is_valid = math.isclose(expected, calculated, abs_tol=0.01)
    description = "Valid" if is_valid else f"Mismatch: Expected {expected}, calculated {calculated}"

    return {"valid": is_valid, "description": description}