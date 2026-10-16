def process(net_income_m_usd, shares_basic_m, eps_basic):
    try:
        if shares_basic_m is not None and shares_basic_m != 0 and net_income_m_usd is not None:
            calculated_eps = net_income_m_usd / shares_basic_m
        else:
            return {"valid": False, "description": "Shares outstanding is zero or missing, cannot verify EPS."}
        if eps_basic is not None:
            eps_diff = abs(calculated_eps - eps_basic)
            rel_diff = eps_diff / max(abs(calculated_eps), 1e-9)

            if eps_diff < 0.01 or rel_diff < 0.05:
                return {"valid": True, "description": "EPS matches calculated value (Net Income / Shares)."}
            else:
                return {"valid": False, "description": "EPS mismatch. Expected ~%.4f, got %.4f." % (calculated_eps, eps_basic)}
        else:
            return {"valid": True, "description": "EPS is missing, cannot validate but formula implies ~%.4f." % calculated_eps}
    except Exception as e:
        return {"valid": False, "description": "Validation failed due to error: %s" % str(e)}
