def process(ebitda_usd_m, pretax_income_usd_m, interest_expense_usd_m):
    # EBITDA + Interest Expense should approximately equal Pretax Income
    # Check: EBITDA >= Pretax Income (since D&A is non-negative by definition of EBITDA - D&A = EBIT)
    # Also: EBITDA + Interest Expense ~= Pretax Income (with some tolerance)
    
    ebitda = ebitda_usd_m
    pretax = pretax_income_usd_m
    interest = interest_expense_usd_m
    
    # Check 1: EBITDA should generally be >= Pretax Income
    ebitda_pretax_ok = ebitda >= pretax
    
    # Check 2: EBITDA + Interest Expense should approximate Pretax Income
    # Tolerance: within 10% or $1M absolute, whichever is smaller
    if pretax != 0:
        tolerance = min(0.10 * abs(pretax), 1.0)
    else:
        tolerance = 0.0
    
    expected_pretax = ebitda + interest
    bridging_ok = abs(expected_pretax - pretax) <= tolerance
    
    # Valid if EBITDA >= Pretax AND bridging equation holds
    valid = ebitda_pretax_ok and bridging_ok
    desc = f"EBITDA={ebitda:.2f}, Pretax={pretax:.2f}, Interest={interest:.2f}. "
    if not ebitda_pretax_ok:
        desc += "EBITDA < Pretax Income (suspicious). "
    if not bridging_ok:
        desc += f"EBITDA+Interest={expected_pretax:.2f} doesn't match Pretax={pretax:.2f} within tolerance {tolerance:.2f}."
    
    return {"valid": valid, "description": desc}