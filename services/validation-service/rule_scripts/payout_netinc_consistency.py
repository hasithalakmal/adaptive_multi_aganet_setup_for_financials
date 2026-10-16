import pandas as pd

def process(dps, eps, payout):
    if pd.isna(payout) or payout == 0:
        return {"valid": True, "description": "Payout is zero or null, no consistency check needed."}
    
    if pd.isna(dps) or pd.isna(eps) or pd.isna(payout):
        return {"valid": False, "description": "Missing required values for consistency check."}

    if eps == 0:
        verdict = (dps == 0) or (isinstance(payout, (int, float)) and pd.isna(payout))
        return {"valid": verdict, "description": "EPS is zero, so payout should be undefined (NaN) or 0."}
    
    expected = dps / eps
    tol = 0.05  # 5% tolerance
    is_valid = abs(expected - payout) <= tol * max(abs(expected), 0.01)
    return {"valid": is_valid, "description": f"Payout consistency check: expected={expected:.4f}, actual={payout:.4f}"}