import numpy as np
def process(nm, netinc, rev):
    try:
        rev = float(rev)
    except:
        return {"valid": False, "description": "rev not numeric"}
    if np.isnan(rev) or rev == 0:
        return {"valid": False, "description": "rev is zero or NaN"}
    netinc = float(netinc)
    nm = float(nm)
    expected = netinc / rev
    if np.isclose(nm, expected, rtol=0.01, atol=1e-12):
        return {"valid": True, "description": "nm matches netinc/rev"}
    return {"valid": False, "description": f"nm={nm:.4f} != netinc/rev={expected:.4f}"}