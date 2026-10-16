def process(*args):
    pretax, tax_rate, net = args
    try:
        expected = pretax - pretax * tax_rate / 100.0
        tol = 1e-2
        valid = abs(expected - net) <= tol
        desc = f"net_income matches expected ({expected:.2f})" if valid else f"net_income {net:.2f} differs from expected {expected:.2f}"
    except Exception as e:
        valid = False
        desc = f"error during validation: {e}"
    return {"valid": valid, "description": desc}
