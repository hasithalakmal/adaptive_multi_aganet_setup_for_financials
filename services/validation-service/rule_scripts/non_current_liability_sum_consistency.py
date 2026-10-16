def process(long_term_borrowings, deferred_tax_liabilities, other_non_current_liabilities, total_non_current_liabilities):
    try:
        ltb = 0.0 if long_term_borrowings is None else float(long_term_borrowings)
        dtl = 0.0 if deferred_tax_liabilities is None else float(deferred_tax_liabilities)
        other = 0.0 if other_non_current_liabilities is None else float(other_non_current_liabilities)
        total = 0.0 if total_non_current_liabilities is None else float(total_non_current_liabilities)
        calc_total = ltb + dtl + other
        valid = abs(calc_total - total) < 0.01
        msg = f"Components sum to {calc_total}, but reported total is {total}"
        if valid:
            msg = "Sum of components matches reported total"
        return {"valid": valid, "description": msg}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric values provided"}