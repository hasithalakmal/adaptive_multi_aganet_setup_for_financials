def process(long_term_borrowings, deferred_tax_liabilities, other_non_current_liabilities, total_non_current_liabilities):
    try:
        ltb = float(long_term_borrowings) if long_term_borrowings is not None else 0.0
        dtl = float(deferred_tax_liabilities) if deferred_tax_liabilities is not None else 0.0
        oncl = float(other_non_current_liabilities) if other_non_current_liabilities is not None else 0.0
        total = float(total_non_current_liabilities) if total_non_current_liabilities is not None else 0.0
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric values"}
    expected = ltb + dtl + oncl
    tolerance = 1.0
    if abs(expected - total) > tolerance:
        return {"valid": False, "description": f"Sum {expected:.2f} does not equal total non-current liabilities {total:.2f}"}
    return {"valid": True, "description": "Sum of components matches total non-current liabilities"}