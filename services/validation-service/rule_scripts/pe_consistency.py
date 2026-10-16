import math

def process(marketcap, netincome, pe_ratio):
    try:
        if not all([marketcap, netincome, pe_ratio]):
            return {"valid": False, "description": "Missing values"}
        calc_pe = marketcap / netincome
        tolerance = abs(calc_pe) * 0.1
        is_valid = abs(calc_pe - pe_ratio) <= tolerance
        return {"valid": is_valid, "description": "PE ratio consistent" if is_valid else "PE ratio inconsistent"}
    except ZeroDivisionError:
        return {"valid": False, "description": "Net income is zero"}
    except Exception:
        return {"valid": False, "description": "Calculation error"}