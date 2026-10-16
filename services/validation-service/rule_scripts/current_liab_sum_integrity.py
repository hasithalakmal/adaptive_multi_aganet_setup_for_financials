import pandas as pd
def process(short_term_borrowings, trade_payables, other_current_liabilities, total_current_liabilities):
    try:
        stb = float(short_term_borrowings) if not pd.isna(short_term_borrowings) else 0.0
        tp = float(trade_payables) if not pd.isna(trade_payables) else 0.0
        ocl = float(other_current_liabilities) if not pd.isna(other_current_liabilities) else 0.0
        tcl = float(total_current_liabilities) if not pd.isna(total_current_liabilities) else None
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric input"}
    if tcl is None:
        return {"valid": False, "description": "Total current liabilities is missing"}
    computed = stb + tp + ocl
    valid = abs(computed - tcl) < 1e-5
    d = "Sum matches" if valid else f"{stb}+{tp}+{ocl} != {tcl}"
    return {"valid": valid, "description": d}