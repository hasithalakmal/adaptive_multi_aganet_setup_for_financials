import math

def process(*args):
    pbit, fc, pbt = args
    if any(v is None for v in (pbit, fc, pbt)):
        return {"valid": False, "description": "One of the fields is missing"}
    expected = pbit - fc
    if pbt == 0:
        tol = 0.005
    else:
        tol = abs(pbt) * 0.005
    is_valid = math.isclose(pbt, expected, abs_tol=tol, rel_tol=0.001)
    status = "PASS" if is_valid else "FAIL"
    desc = f"PBT calculation {status}: PBIT - Finance Costs = {expected:.2f} vs Reported PBT = {pbt:.2f}"
    return {"valid": is_valid, "description": desc}