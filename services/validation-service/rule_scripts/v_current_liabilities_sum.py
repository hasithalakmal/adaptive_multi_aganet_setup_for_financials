def process(*args):
    stb, tp, ocl, tcl = args
    s = stb + tp + ocl
    tol = 1e-6 * (1 + abs(tcl))
    valid = abs(s - tcl) <= tol
    return {"valid": valid, "description": "Sum of current liabilities components matches total within tolerance"}
