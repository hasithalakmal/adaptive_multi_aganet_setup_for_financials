import math

def process(ebit_usd_m, interest_expense_usd_m, pretax_income_usd_m):
    if any(x is None for x in (ebit_usd_m, interest_expense_usd_m, pretax_income_usd_m)):
        return {"valid": False, "description": "Missing values in input"}
    
    calculated = ebit_usd_m - interest_expense_usd_m
    is_consistent = math.isclose(calculated, pretax_income_usd_m, rel_tol=0.01, abs_tol=0.01)
    return {
        "valid": is_consistent,
        "description": f"EBIT {ebit_usd_m} - Interest {interest_expense_usd_m} = {calculated}, Expected Pretax: {pretax_income_usd_m}"
    }