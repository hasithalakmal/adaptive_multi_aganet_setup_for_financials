def process(ebitda_m, interest_m, ebit_m, tax_m, ni_m):
    expected = ebitda_m - interest_m if ebitda_m is not None and interest_m is not None else None
    if expected is not None and ni_m is not None:
        valid = abs(expected - ni_m) <= max(1e-6, abs(expected) * 1e-3)
        return {"valid": valid, "description": f"EBITDA(-Int)={expected:.4f} vs NI={ni_m:.4f}"}
    expected_ebit = ebit_m - interest_m - tax_m if None not in (ebit_m, interest_m, tax_m) else None
    if expected_ebit is not None and ni_m is not None:
        valid = abs(expected_ebit - ni_m) <= max(1e-6, abs(expected_ebit) * 1e-3)
        return {"valid": valid, "description": f"EBIT(-Int-Tax)={expected_ebit:.4f} vs NI={ni_m:.4f}"}
    return {"valid": False, "description": "Missing required fields"}