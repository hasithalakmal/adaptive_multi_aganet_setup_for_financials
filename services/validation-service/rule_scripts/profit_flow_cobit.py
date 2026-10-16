import math

def process(gross_earnings, selling_general_admin, profit_before_interest_tax):
    try:
        if any(v is None or not isinstance(v, (int, float)) for v in (gross_earnings, selling_general_admin, profit_before_interest_tax)):
            return {"valid": False, "description": "Fields contain non-numeric or null values."}
        calc = gross_earnings - selling_general_admin
        tol = max(1e-8, 1e-6 * max(abs(gross_earnings), abs(selling_general_admin), abs(profit_before_interest_tax), 1.0))
        val = math.isclose(calc, profit_before_interest_tax, abs_tol=tol, rel_tol=1e-9)
        return {"valid": val, "description": f"Profit Before Interest and Tax is {'consistent with' if val else 'inconsistent with'} Gross Earnings minus S/G/A expenses."}
    except (Exception,):
        return {"valid": False, "description": "Error during validation due to unexpected type or format."}