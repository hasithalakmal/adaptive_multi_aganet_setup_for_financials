import numpy as np
import re
def process(revenue_usd_m, cost_of_goods_usd_m, gross_profit_usd_m):
    tol = 1.0
    valid=True
    desc=""
    
    # Handle empty values
    if revenue_usd_m is None or (isinstance(revenue_usd_m, float) and np.isnan(revenue_usd_m)):
        return {"valid": False, "description": "revenue_usd_m is missing or NaN"}
    if cost_of_goods_usd_m is None or (isinstance(cost_of_goods_usd_m, float) and np.isnan(cost_of_goods_usd_m)):
        return {"valid": False, "description": "cost_of_goods_usd_m is missing or NaN"}
    if gross_profit_usd_m is None or (isinstance(gross_profit_usd_m, float) and np.isnan(gross_profit_usd_m)):
        return {"valid": False, "description": "gross_profit_usd_m is missing or NaN"}
        
    # Handle strings
    try:
        rev = float(revenue_usd_m)
        cog = float(cost_of_goods_usd_m)
        gp = float(gross_profit_usd_m)
    except (ValueError, TypeError) as e:
        return {"valid": False, "description": f"Invalid numeric format: {str(e)}"}
        
    # Handle boolean
    if isinstance(revenue_usd_m, bool) or isinstance(cost_of_goods_usd_m, bool) or isinstance(gross_profit_usd_m, bool):
        return {"valid": False, "description": "Boolean values not allowed for numeric fields"}
        
    # Handle ranges (start-end)
    if isinstance(revenue_usd_m, str) and '-' in revenue_usd_m and not revenue_usd_m.startswith('-'):
        return {"valid": False, "description": "Range values not allowed for validated fields"}
    if isinstance(cost_of_goods_usd_m, str) and '-' in cost_of_goods_usd_m and not cost_of_goods_usd_m.startswith('-'):
        return {"valid": False, "description": "Range values not allowed for validated fields"}
    if isinstance(gross_profit_usd_m, str) and '-' in gross_profit_usd_m and not gross_profit_usd_m.startswith('-'):
        return {"valid": False, "description": "Range values not allowed for validated fields"}
        
    # Handle placeholder values
    if str(gross_profit_usd_m).strip() in ['TBD', 'N/A', 'null', 'NA', 'none']:
        return {"valid": False, "description": "Placeholder value not allowed for validated fields"}
    
    # Calculate expected gross profit
    expected_gp = rev - cog
        
    # Check with tolerance
    if abs(expected_gp - gp) > tol:
        valid = False
        desc = f"Gross profit mismatch: expected {round(expected_gp,4)}, got {round(gp,4)}"
        
    return {"valid": valid, "description": desc if not valid else "OK"}