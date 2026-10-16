import math

def process(gm, grossp, rev):
    try:
        if rev is None or rev == 0:
            return {"valid": False, "description": "Revenue is zero or None"}
        expected = grossp / rev
        if gm is None or grossp is None:
            return {"valid": False, "description": "gm or grossp is None"}
        # Check approximate equality with tolerance of 0.01 (1 percentage point)
        if math.isnan(expected) or math.isinf(expected):
            return {"valid": False, "description": "Invalid calculation result"}
        is_valid = abs(gm - expected) < 0.01
        return {
            "valid": is_valid,
            "description": f"gm={gm} vs calculated {expected:.4f}"
        }
    except Exception as e:
        return {"valid": False, "description": f"Error: {str(e)}"}