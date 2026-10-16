def process(*args):
    fcf, capex, ocf = args
    if any(v is None for v in (fcf, capex, ocf)):
        return {"valid": True, "description": "Missing values skip validation"}
    if ocf <= 0:
        return {"valid": True, "description": "Non-positive Operating CF, FCF/Capex check not applicable"}
    rhs = fcf + capex
    diff = abs(rhs - ocf)
    tol = max(1e-6, 0.1 * abs(ocf))
    if diff <= tol:
        return {"valid": True, "description": "FCF + Capex approx equals Operating CF"}
    return {"valid": False, "description": f"FCF({fcf}) + Capex({capex}) = {rhs}, expected ~Operating CF {ocf}", "output": {"fcf_m_usd": fcf}}