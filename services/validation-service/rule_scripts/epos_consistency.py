import math

def process(profit_before_tax, tax_charge, profit_after_tax):
    try:
        pbt = float(profit_before_tax)
        tc = float(tax_charge)
        pat = float(profit_after_tax)
    except Exception:
        return {"valid": False, "description": "Inputs must be numeric"}
    
    if math.isnan(pbt) or math.isnan(tc) or math.isnan(pat):
        return {"valid": False, "description": "NaN values detected"}

    expected = pbt - tc
    
    tolerance = max(1.0, abs(pbt) * 1e-9)
    
    if abs(expected - pat) > tolerance:
        ratio = (expected - pat) / abs(expected) if expected != 0 else 0
        desc = f"Inconsistent: Expected {expected:.4f}, got {pat:.4f} (deviation: {ratio*100:.2f}%)"
        return {"valid": False, "description": desc}
    
    return {"valid": True, "description": "Profit consistency check passed"}