import re

def process(operating_cf_m_usd, capex_m_usd, fcf_m_usd):
    def _parse(v):
        if v is None:
            return None
        try:
            if isinstance(v, (int, float)):
                return float(v)
            s = str(v).replace('$', '').replace(',', '').strip()
            neg = s.startswith('(') and s.endswith(')')
            s = s.strip('()').replace('m', '').replace('M', '')
            val = float(s)
            return -val if neg else val
        except Exception:
            return None

    op_cf = _parse(operating_cf_m_usd)
    cap = _parse(capex_m_usd)
    fcf = _parse(fcf_m_usd)

    if op_cf is None or cap is None or fcf is None:
        return {"valid": False, "description": "Invalid or unparseable numeric input(s)."}

    fcf_expected = op_cf - cap
    diff = abs(fcf_expected - fcf)
    tol = max(0.01, 0.005 * abs(fcf_expected))

    if diff <= tol:
        return {"valid": True, "description": "FCF is consistent with Operating CF minus Capex."}
    else:
        return {"valid": False, "description": "FCF does not match Operating CF minus Capex (diff: {}).".format(round(diff, 4))}