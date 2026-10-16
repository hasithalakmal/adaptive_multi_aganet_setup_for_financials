def process(*args):
    try:
        dps, shares_basic_m, net_income_m_usd = args
        expected = dps * shares_basic_m
        if abs(expected - net_income_m_usd) <= 0.05 * net_income_m_usd:
            return {"valid": True, "description": "Within tolerance"}
        else:
            return {"valid": False, "description": "Mismatch exceeds tolerance"}
    except Exception as e:
        return {"valid": False, "description": str(e)}