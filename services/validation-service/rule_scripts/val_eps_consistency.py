import math

def process(profit_after_tax, headcount, basic_earnings_per_share):
    valid = False

    if profit_after_tax is not None and headcount is not None and basic_earnings_per_share is not None:
        if headcount == 0:
            valid = basic_earnings_per_share == 0
        else:
            expected = profit_after_tax / headcount
            valid = math.isclose(expected, basic_earnings_per_share, rel_tol=1e-4, abs_tol=1e-4)

    description = "EPS consistency validated successfully"
    if not valid:
        description = "EPS does not match profit_after_tax / headcount within tolerance"

    return {"valid": valid, "description": description}