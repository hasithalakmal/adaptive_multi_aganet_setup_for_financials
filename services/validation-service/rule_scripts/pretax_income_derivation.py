import re
import math

def process(ebit_usd_m, interest_expense_usd_m, pretax_income_usd_m):
    try:
        ebit = float(ebit_usd_m)
        interest = float(interest_expense_usd_m)
        pretax = float(pretax_income_usd_m)
        expected = ebit - interest
        tolerance = 0.001
        if math.isclose(expected, pretax, rel_tol=1e-9, abs_tol=tolerance):
            return {"valid": True, "description": "Pre-tax income matches EBIT minus Interest Expense."}
        else:
            return {"valid": False, "description": f"Pre-tax income {pretax} does not match EBIT minus Interest Expense {expected}."}
    except (ValueError, TypeError, OverflowError):
        return {"valid": False, "description": "Invalid input; unable to verify pre-tax income derivation."}