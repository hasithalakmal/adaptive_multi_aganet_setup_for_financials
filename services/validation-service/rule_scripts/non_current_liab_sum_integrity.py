def process(long_term_borrowings, deferred_tax_liabilities, other_non_current_liabilities, total_non_current_liabilities):
    components = [long_term_borrowings, deferred_tax_liabilities, other_non_current_liabilities]
    current_sum = sum(c for c in components if c is not None)
    is_valid = abs(current_sum - total_non_current_liabilities) < 0.01
    desc = f"Sum of components ({current_sum}) matches total ({total_non_current_liabilities})" if is_valid else f"Mismatch: sum {current_sum} != total {total_non_current_liabilities}"
    return {"valid": is_valid, "description": desc}