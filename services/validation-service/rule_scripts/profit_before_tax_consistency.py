import math
import pandas as pd

def process(profit_before_interest_tax, finance_costs, profit_before_tax):
    try:
        if any(pd.isna(x) for x in [profit_before_interest_tax, finance_costs, profit_before_tax]):
            return {"valid": False, "description": "Missing values"}
        expected = profit_before_interest_tax - finance_costs
        if math.isclose(expected, profit_before_tax, rel_tol=1e-6, abs_tol=0.01):
            return {"valid": True, "description": "Consistent"}
        return {"valid": False, "description": "Mismatch: expected " + str(expected)}
    except Exception as e:
        return {"valid": False, "description": "Error: " + str(e)}