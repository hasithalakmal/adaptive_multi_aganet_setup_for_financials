import pandas as pd

def process(gross_profit_m_usd, revenue_m_usd, cogs_m_usd):
    # Check if expected gross profit exists
    expected = revenue_m_usd - cogs_m_usd
    
    # Handle NaN values
    if pd.isna(gross_profit_m_usd) or pd.isna(revenue_m_usd) or pd.isna(cogs_m_usd):
        return {"valid": False, "description": "Missing values, equality cannot be validated"}
    
    # Ensure types are numeric
    try:
        gp = float(gross_profit_m_usd)
        rev = float(revenue_m_usd)
        cogs = float(cogs_m_usd)
        expected_gp = rev - cogs
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric types in inputs"}
    
    # Check equality with rounding tolerance for floating point
    tolerance = 1e-6
    if abs(gp - expected_gp) < tolerance:
        return {"valid": True, "description": "Gross profit equals revenue minus COGS"}
    else:
        return {"valid": False, "description": f"Gross profit {gp:.2f} does not equal expected {expected_gp:.2f}"}