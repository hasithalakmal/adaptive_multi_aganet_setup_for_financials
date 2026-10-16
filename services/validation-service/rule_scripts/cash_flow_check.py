import math

def process(*args):
    try:
        ops, inv, fin, net = (float(x) if x is not None else 0.0 for x in args[:4])
        calc = ops + inv + fin
        valid = not any(math.isnan(x) for x in (ops, inv, fin, net)) and math.isclose(calc, net, abs_tol=0.01)
        return {"valid": valid, "description": f"Computed {calc:.2f} vs reported {net:.2f}" if valid else f"Mismatch: computed {calc:.2f} != reported {net:.2f}"}
    except Exception as e:
        return {"valid": False, "description": f"Error: {e}"}