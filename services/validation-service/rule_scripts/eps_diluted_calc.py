import math

def process(net_income_m_usd, shares_diluted_m, eps_diluted):
    try:
        expected = net_income_m_usd / shares_diluted_m
        is_valid = math.isclose(expected, eps_diluted, rel_tol=1e-9, abs_tol=1e-9)
    except ZeroDivisionError:
        is_valid = False
    except (TypeError, ValueError):
        is_valid = False
    return {"valid": is_valid, "description": "Diluted EPS matches Net Income / Diluted Shares Outstanding" if is_valid else "Diluted EPS does not match calculation"}