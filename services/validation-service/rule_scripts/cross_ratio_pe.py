import math

def process(pe, nm):
    if nm == 0:
        return {"valid": False, "description": "nm is zero"}
    expected = 1.0 / nm
    tol = 0.01
    valid = abs(pe - expected) <= tol
    desc = f"pe ({pe}) vs expected 1/nm ({expected:.4f})" if not valid else "pe matches 1/nm within tolerance"
    return {"valid": valid, "description": desc}