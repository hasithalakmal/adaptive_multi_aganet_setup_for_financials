def process(*args):
    ocf, capex, fcf = args
    expected = ocf - capex
    valid = abs(fcf - expected) < 0.01
    return {"valid": valid, "description": f"FCF {'matches' if valid else 'does not match'} OCF - CapEx: {fcf} vs {expected}"}