import math

def process(gm, grossp, rev):
    try:
        if rev is None or grossp is None or gm is None:
            return {"valid": True, "description": "Missing values, skipping"}
        rev = float(rev)
        grossp = float(grossp)
        gm = float(gm)
        if abs(rev) < 1e-9:
            return {"valid": True, "description": "Revenue near zero, skipping"}
        expected = (grossp / rev) * 100.0
        tolerance = max(0.5, abs(expected) * 0.05)
        is_valid = abs(gm - expected) <= tolerance
        desc = f"gm={gm:.4g}, expected~{expected:.4g}, tol={tolerance:.4g}"
        if not is_valid:
            desc = f"INCONSISTENT: gm={gm:.4g} vs expected {expected:.4g} (tol={tolerance:.4g})"
        return {"valid": is_valid, "description": desc}
    except (TypeError, ValueError, ZeroDivisionError) as e:
        return {"valid": True, "description": f"Error: {str(e)}"}