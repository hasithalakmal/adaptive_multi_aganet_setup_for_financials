import pandas as pd

def process(operating_cf_usd_m, investing_cf_usd_m, financing_cf_usd_m):
    vals = [operating_cf_usd_m, investing_cf_usd_m, financing_cf_usd_m]
    if all(pd.isna(v) for v in vals):
        return {"valid": False, "description": "All cash flow fields are missing"}
    
    valid_components = [v for v in vals if pd.notna(v)]
    if not valid_components:
        return {"valid": False, "description": "No valid cash flow data to validate"}
        
    try:
        total_change = sum(valid_components)
        desc = f"Sum of available CF components: {total_change:.2f}M USD"
        # Basic sanity: Values should be finite, not infinite
        if any(abs(v) > 1e15 for v in valid_components):
            return {"valid": False, "description": "Values appear abnormally large or corrupted"}
        
        return {"valid": True, "description": desc}
    except Exception as e:
        return {"valid": False, "description": f"Calculation error: {str(e)}"}