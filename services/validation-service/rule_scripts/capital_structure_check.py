
import math


def process(*args):
    if len(args) != 3:
        return {"valid": False, "description": "Expected 3 arguments"}
    
    total_liabilities, total_equity, total_assets = args
    
    try:
        l_val = float(total_liabilities)
        e_val = float(total_equity)
        a_val = float(total_assets)
        sum_l_e = l_val + e_val
        tolerance = 0.01 * max(abs(a_val), 1.0)
        is_valid = math.isclose(sum_l_e, a_val, abs_tol=tolerance)
        desc = f"Total Liabilities ({l_val:.2f}) + Total Equity ({e_val:.2f}) = {sum_l_e:.2f}; Total Assets = {a_val:.2f}"
        desc += "; Matches" if is_valid else "; Mismatch"
        return {"valid": is_valid, "description": desc}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid input, could not convert to numbers"} 