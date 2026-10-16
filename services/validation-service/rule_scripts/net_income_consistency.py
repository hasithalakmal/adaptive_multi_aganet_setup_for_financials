def process(pretax_income_m_usd, tax_rate_pct, net_income_m_usd):
    try:
        pretax = float(pretax_income_m_usd)
        rate = float(tax_rate_pct)
        net = float(net_income_m_usd)
        expected = pretax - (pretax * rate / 100.0)
        diff = abs(net - expected)
        valid = diff <= 0.01
        desc = f"Net income ({net:.4f}) vs expected ({expected:.4f}), diff={diff:.6f}"
        return {"valid": valid, "description": desc}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid or non-numeric input"}
