import numpy as np

def process(*args):
    tax_e = args[1]
    pretax = args[0]
    ni = args[2]
    tol = 0.5  # million USD tolerance
    if np.any([np.isnan(x) for x in (pretax, tax_e, ni)]):
        return {"valid": False, "description": "NaN value found"}
    expected = pretax - tax_e
    v = abs(ni - expected) <= tol
    d = f"Net Income ({ni:.2f}) vs Expected ({expected:.2f}), diff {abs(ni-expected):.4f}m"
    return {"valid": bool(v), "description": d}