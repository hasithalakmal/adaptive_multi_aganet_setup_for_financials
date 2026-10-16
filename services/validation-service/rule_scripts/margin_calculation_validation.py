import re

def process(*args):
    try:
        gm, om, nm, grossp, opinc, netinc, rev = args
        if rev is None or rev == 0:
            return {"valid": False, "description": "Revenue is zero or null"}
        tol = 0.01
        valid_gm = abs((grossp / rev) - gm) <= tol
        valid_om = abs((opinc / rev) - om) <= tol
        valid_nm = abs((netinc / rev) - nm) <= tol
        if not (valid_gm and valid_om and valid_nm):
            return {"valid": False, "description": "Margin ratios do not match income components within tolerance"}
        return {"valid": True, "description": "All margins valid"}
    except Exception as e:
        return {"valid": False, "description": str(e)}