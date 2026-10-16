import math

def process(net_income_usd_m, shares_outstanding_m, eps_basic):
    try:
        ni, shares = float(net_income_usd_m), float(shares_outstanding_m)
        eps = float(eps_basic)
        if shares == 0 or math.isnan(ni) or math.isnan(shares) or math.isnan(eps):
            return {"valid": False, "description": "Invalid or missing numeric values"}
        expected = ni / shares
        diff = abs(expected - eps)
        rel_diff = diff / max(abs(expected), abs(eps), 1e-10)
        if diff <= 0.01 or rel_diff <= 0.01:
            return {"valid": True, "description": "EPS consistency check passed"}
        return {"valid": False, "description": f"EPS mismatch: expected {expected:.4f}, got {eps}"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Non-numeric input provided"}