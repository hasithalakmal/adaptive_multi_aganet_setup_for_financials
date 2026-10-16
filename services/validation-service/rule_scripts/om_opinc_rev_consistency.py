import math

def process(om, opinc, rev):
    try:
        if om is None or opinc is None or rev is None:
            return {"valid": True, "description": "No value to validate"}
        if rev == 0:
            return {"valid": False, "description": "Revenue is zero, cannot compute margin"}
        calculated = (opinc / rev) * 100
        if math.isnan(om) or math.isnan(calculated):
            return {"valid": False, "description": "Value or calculated margin is NaN"}
        tolerance = max(1.0, abs(calculated) * 0.01)
        valid = abs(om - calculated) <= tolerance
        if valid:
            desc = f"Operating margin {om:.2f} matches calculated {calculated:.2f} within tolerance {tolerance:.2f}"
        else:
            desc = f"Operating margin {om:.2f} differs from calculated {calculated:.2f} (diff: {abs(om - calculated):.2f} > tolerance: {tolerance:.2f})"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": f"Error during validation: {str(e)}"}