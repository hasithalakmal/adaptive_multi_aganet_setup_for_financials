import pandas as pd
def process(gross_earnings, selling_general_admin, profit_before_interest_tax):
    if any(pd.isna(x) for x in [gross_earnings, selling_general_admin, profit_before_interest_tax]):
        return {"valid": False, "description": "Missing values detected"}
    expected = gross_earnings - selling_general_admin
    tolerance = max(0.01, abs(expected) * 0.0001)
    is_valid = abs(expected - profit_before_interest_tax) <= tolerance
    return {"valid": is_valid, "description": f"Consistency check: {gross_earnings} - {selling_general_admin} = {expected:.2f}, reported profit = {profit_before_interest_tax:.2f}"}