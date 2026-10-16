def process(*args):
    ocf, capex, fcf = args
    tol = 1.0
    if ocf is None or capex is None or fcf is None:
        return {"valid": False, "description": "Missing values"}
    calc = ocf - capex
    valid = abs(calc - fcf) <= tol
    desc = f"OCF({ocf}) - Capex({capex}) = {calc:.2f}, FCF={fcf:.2f}"
    if valid:
        desc += " - within tolerance"
    else:
        desc += f" - diff={fccf - calc:.2f}"
    return {"valid": valid, "description": desc}