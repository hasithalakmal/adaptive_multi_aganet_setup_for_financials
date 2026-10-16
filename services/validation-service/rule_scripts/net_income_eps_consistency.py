def process(*args):
    try:
        net, eps, shares = args
        expected = eps * shares
        valid = abs(net - expected) < 1e-6
        desc = f"net_income_m_usd {'matches' if valid else 'does not match'} eps_basic*shares_basic_m ({net} vs {expected})"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": f"error: {e}"}