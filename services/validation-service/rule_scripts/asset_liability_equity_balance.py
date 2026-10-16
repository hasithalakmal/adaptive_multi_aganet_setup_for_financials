import math

def process(total_assets_m_usd, total_liabilities_m_usd, equity_m_usd):
    valid = all(x is not None and not math.isnan(x) for x in [total_assets_m_usd, total_liabilities_m_usd, equity_m_usd])
    if not valid:
        return {"valid": False, "description": "Missing or invalid values"}
    diff = total_assets_m_usd - (total_liabilities_m_usd + equity_m_usd)
    balance_ok = abs(diff) < 1e-5
    return {"valid": balance_ok, "description": ("Balances verified" if balance_ok else "Assets and liabilities+equity mismatch")}