import numpy as np

def process(*args):
    pbt, fc, pbit = args
    if any(v is None or pd.isna(v) for v in (pbt, fc, pbit)):
        return {"valid": False, "description": "Missing values"}
    expected = pbt + fc
    if np.isclose(pbit, expected, rtol=1e-6, atol=1e-8):
        return {"valid": True, "description": "EBITDA consistent"}
    else:
        return {"valid": False, "description": f"EBITDA mismatch: {pbit} != {expected}"}