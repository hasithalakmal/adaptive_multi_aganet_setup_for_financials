import math

def process(*args):
    eps_basic, shares_outstanding_m, net_income_usd_m = args
    
    if any(param is None for param in [eps_basic, shares_outstanding_m, net_income_usd_m]):
        return {"valid": False, "description": "Missing required fields for validation"}
    
    try:
        eps_basic = float(eps_basic)
        shares_outstanding_m = float(shares_outstanding_m)
        net_income_usd_m = float(net_income_usd_m)
        
        eps_basic = abs(eps_basic) / abs(shares_outstanding_m)
        is_consistent = math.isclose(eps_basic, shares_outstanding_m, rel_tol=0.1, abs_tol=0.1)
        
        return {
            "valid": is_consistent,
            "description": f"EPS consistency check: {'passed' if is_consistent else 'failed'}". 
                           f" (calculated: {eps_basic:.4f}, reported: {shares_outstanding_m:.4f})"
        }
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid input values"}