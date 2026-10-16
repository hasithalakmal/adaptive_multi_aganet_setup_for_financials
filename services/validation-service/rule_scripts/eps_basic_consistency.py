import pandas as pd

def process(net_income_m_usd, shares_basic_m, eps_basic):
    # Check if inputs are valid
    if not all(isinstance(x, (int, float)) for x in [net_income_m_usd, shares_basic_m, eps_basic]):
        return {"valid": False, "description": "Inputs must be numeric"}
    
    # Check for division by zero
    if shares_basic_m == 0:
        return {"valid": False, "description": "shares_basic_m cannot be zero"}
    
    # Calculate expected EPS
    calculated_eps = net_income_m_usd / shares_basic_m
    
    # Compare with tolerance (using pandas for better comparison)
    if pd.isclose(calculated_eps, eps_basic, rtol=1e-5, atol=1e-8):
        return {"valid": True, "description": "EPS basic is consistent with net income and shares"}
    else:
        return {"valid": False, "description": f"EPS basic ({eps_basic}) does not match calculated value ({calculated_eps:.4f})"}