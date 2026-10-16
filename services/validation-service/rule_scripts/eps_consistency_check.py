"""EPS consistency check."""
import math

def process(*args):
    net_income = args[0]
    eps_basic = args[1]
    shares = args[2]
    if net_income is None or eps_basic is None or shares is None:
        return {"valid": False, "description": "Missing input values"}
    if shares == 0:
        return {"valid": False, "description": "Shares outstanding is zero"}
    implied_eps = net_income / shares
    tolerance = max(0.05 * abs(eps_basic), 0.0001)
    if abs(implied_eps - eps_basic) <= tolerance:
        return {"valid": True, "description": "EPS is consistent with net income and shares outstanding"}
    else:
        return {"valid": False, "description": "EPS of {0} does not match implied EPS of {1:.4f} from net income and shares".format(eps_basic, implied_eps)}