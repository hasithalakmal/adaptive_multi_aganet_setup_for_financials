import re

def process(*args):
    ebit, interest, pretax = args
    try:
        ebit_f, interest_f, pretax_f = float(ebit), float(interest), float(pretax)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Non-numeric input detected"}
    # EBIT - interest = pretax (assuming no other income/expense)
    implied_pretax = ebit_f - interest_f
    if abs(implied_pretax - pretax_f) > 0.5:  # tolerance of 0.5M
        return {"valid": False, "description": f"Mismatch: implied {implied_pretax:.2f}M vs actual {pretax_f:.2f}M"}
    return {"valid": True, "description": "Flow consistent within tolerance"}