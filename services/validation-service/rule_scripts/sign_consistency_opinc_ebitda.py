import re

def process(opinc, ebitda):
    try:
        float(opinc)
        float(ebitda)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Non-numeric input"}
    
    # If either is very close to zero, no strict sign conflict
    if abs(float(opinc)) < 0.01 or abs(float(ebitda)) < 0.01:
        return {"valid": True, "description": "Zero or near-zero values"}
    
    # Signs must match unless one is a small outlier (handled by simple sign check)
    if (float(opinc) > 0 and float(ebitda) < 0) or (float(opinc) < 0 and float(ebitda) > 0):
        return {"valid": False, "description": "Sign mismatch between Operating Income and EBITDA"}
    
    return {"valid": True, "description": "Signs consistent"}