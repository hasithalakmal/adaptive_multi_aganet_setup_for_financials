import math

def process(turnover, cost_of_sales, selling_general_admin, profit_before_interest_tax):
    try:
        t, cs, sga, pb_it = float(turnover), float(cost_of_sales), float(selling_general_admin), float(profit_before_interest_tax)
        computed = t - cs - sga
        tol = max(abs(pb_it) * 1e-6, 0.01)
        valid = math.isclose(computed, pb_it, abs_tol=tol)
        return {"valid": valid, "description": "Income statement flow verified" if valid else "Income statement mismatch"}
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid numeric input"}
