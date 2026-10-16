def process(pretax_income_m_usd, tax_rate_pct, net_income_m_usd):
    try:
        pretax = float(pretax_income_m_usd)
        tax_rate = float(tax_rate_pct) / 100.0
        net = float(net_income_m_usd)
        expected = pretax * (1 - tax_rate)
        base = abs(net) if abs(net) > 0 else 1.0
        valid = abs(expected - net) / base <= 0.05
        msg = 'Net income consistent with pretax and tax rate' if valid else 'Net income inconsistent with pretax income and tax rate'
        return {'valid': valid, 'description': msg}
    except Exception as e:
        return {'valid': False, 'description': 'Validation failed: ' + str(e)}